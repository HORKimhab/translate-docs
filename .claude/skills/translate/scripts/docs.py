import argparse
import datetime
import hashlib
import html
import http.client
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from string import Template
from typing import NamedTuple
from urllib.parse import unquote

import pypdf
import resvg_py
import yaml
from khmercut import tokenize
from markdown_it import MarkdownIt
from mdit_py_plugins.footnote import footnote_plugin
from mdit_py_plugins.front_matter import front_matter_plugin

SKILL = Path(__file__).resolve().parent.parent
REQUIRED = ("title", "url", "publisher", "license", "accessed")
PART_LIMIT = 8000
PART_MINIMUM = 2000
CUT_ODDS = 6
PICTURE_ZOOM = 3
TELEGRAM_API = "https://api.telegram.org"
TELEGRAM_LIMIT = 50_000_000
TELEGRAM_TIMEOUT = 120
TITLE_LIMIT = 800
FILE_TITLE_LIMIT = 120
FILE_SUFFIXES = {"km": "kh"}
OPEN_CHAT_SIGNS = ("username", "active_usernames", "linked_chat_id", "location")
WORD_BREAK = "\u200b"
KHMER_RUN = re.compile(r"[\u1780-\u17ff]+")
KHMER_LETTER = re.compile(r"[\u1780-\u17b3]")
MARKDOWN = (
    MarkdownIt("commonmark", {"html": False})
    .enable(["table", "strikethrough"])
    .use(footnote_plugin)
    .use(front_matter_plugin)
)
LINK = re.compile(r"(\]\(|^ {0,3}\[[^\]\n]+\]:[ \t]*)#([^)\s]+)", re.MULTILINE)
HEADING_ID = re.compile(r"\s*\{#([^}\s]+)\}$")
ANCHOR = re.compile(r'^<a id="part-([^"\n]+)"></a>$', re.MULTILINE)
REFERENCE_ANCHOR = '<a id="source-reference"></a>'
ANY_ANCHOR = re.compile(r'^<a id="(part-[^"\n]+|source-reference)"></a>$', re.MULTILINE)


class Problem(Exception):
    pass


class Part(NamedTuple):
    text: str
    hash: str


class State(NamedTuple):
    name: str
    edited: bool = False

    def __str__(self):
        return f"{self.name},edited" if self.edited else self.name


class Fonts(NamedTuple):
    heading: str
    body: str


def digest(text):
    return hashlib.sha256(text.strip().encode()).hexdigest()[:16]


def run_tool(*command):
    if not shutil.which(command[0]):
        raise Problem(f"{command[0]} is missing: brew install weasyprint poppler")
    result = subprocess.run(["nice", "-n", "10", *map(str, command)], capture_output=True)
    errors = result.stderr.decode(errors="replace").strip()
    if result.returncode:
        raise Problem(f"{command[0]} failed: {errors[-300:]}")
    return result.stdout.decode(errors="replace"), errors


def forbids_translation(license_name):
    name = re.sub(r"[\W_]+", " ", license_name.lower()).strip()
    if re.search(r"(?<!no )(?<!without )written permission", name):
        return False
    return bool(
        re.search(
            r"\bnd\b|\bno ?deriv|all rights reserved|proprietary|unknown|unclear|unspecified"
            r"|\bno licen[sc]e|\bnot (specified|stated|known|given|found)|without written"
            r"|no written|^(none|n a|tbd)$",
            name,
        )
    )


def load_meta(folder):
    path = folder / "meta.yml"
    if not path.is_file():
        raise Problem(f"{path} is missing")
    meta = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    missing = [key for key in REQUIRED if not meta.get(key)]
    if missing:
        raise Problem(f"{path} needs: {', '.join(missing)}")
    if forbids_translation(str(meta["license"])):
        raise Problem(f"{path}: license {meta['license']} does not allow sharing translations")
    return meta


def save_meta(folder, meta):
    text = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    (folder / "meta.yml").write_text(text, encoding="utf-8")


def read_language(lang):
    return (SKILL / "languages" / f"{lang}.md").read_text(encoding="utf-8")


def check_language(lang):
    supported = sorted(path.stem for path in (SKILL / "languages").glob("*.md"))
    if lang not in supported:
        raise Problem(f"language {lang} is not supported; supported: {', '.join(supported)}")


def find_source(folder):
    found = [folder / f"source.{ext}" for ext in ("md", "txt", "pdf")]
    found = [path for path in found if path.is_file()]
    if len(found) != 1:
        raise Problem(f"{folder} needs exactly one source.md, source.txt, or source.pdf")
    return found[0]


def split_sections(text):
    lines = text.splitlines(keepends=True)
    blocks = [token for token in MARKDOWN.parse(text) if token.level == 0 and token.map]
    sections = [[]]
    for number, token in enumerate(blocks):
        start = token.map[0] if number else 0
        end = blocks[number + 1].map[0] if number + 1 < len(blocks) else len(lines)
        if token.tag in ("h1", "h2") and token.type == "heading_open" and sections[-1]:
            sections.append([])
        block = "".join(lines[start:end])
        sections[-1] += split_block(block) if token.type == "paragraph_open" else [block]
    return sections


def split_block(block):
    if len(block) <= PART_LIMIT:
        return [block]
    pieces = []
    for sentence in re.findall(r".+?(?:\n|[.!?។]\s+|\Z)", block, re.DOTALL):
        while len(sentence) > PART_LIMIT:
            end = sentence.rfind(" ", 1, PART_LIMIT) + 1 or PART_LIMIT
            pieces.append(sentence[:end])
            sentence = sentence[end:]
        pieces.append(sentence)
    return pieces


def join_blocks(blocks):
    chunks, current = [], ""
    for block in blocks:
        if current and len(current) + len(block) > PART_LIMIT:
            chunks.append(current)
            current = ""
        current += block
        if len(current) >= PART_MINIMUM and int(digest(block), 16) % CUT_ODDS == 0:
            chunks.append(current)
            current = ""
    return [chunk.strip() for chunk in [*chunks, current] if chunk.strip()]


def split_heading(heading):
    found = HEADING_ID.search(heading)
    return (heading[: found.start()], found[1]) if found else (heading, None)


def find_headings(text):
    tokens = MARKDOWN.parse(text)
    return [
        tokens[number + 1].content
        for number, token in enumerate(tokens)
        if token.type == "heading_open"
    ]


def text_parts(path):
    parts = {}
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix == ".md":
        sections = split_sections(text)
    else:
        paragraphs = re.findall(r".+?(?:\n\s*\n|\Z)", text, re.DOTALL)
        sections = [[piece for block in paragraphs for piece in split_block(block)]]
    for blocks in sections:
        first = MARKDOWN.parse(blocks[0])[:2] if blocks and path.suffix == ".md" else []
        titled = len(first) == 2 and first[0].tag in ("h1", "h2")
        title = split_heading(first[1].content)[0] if titled else ""
        base = re.sub(r"[^\w]+", "-", title.lower()).strip("-_")
        for chunk in join_blocks(blocks):
            name = base or "text"
            number = 2
            while name in parts:
                name = f"{base or 'text'}-{number}"
                number += 1
            parts[name] = chunk
    return parts


def link_targets(parts):
    targets = {}
    for name, part in parts.items():
        for heading in find_headings(part.text):
            title, written_id = split_heading(heading)
            base = written_id or re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
            slug, number = base, 1
            while slug in targets:
                slug = f"{base}-{number}"
                number += 1
            targets[slug] = name
    return targets


def point_links(text, parts):
    targets, missing = link_targets(parts), []

    def replace(match):
        target = unquote(match[2])
        if target.removeprefix("part-") in parts and target.startswith("part-"):
            return match[0]
        if target not in targets:
            missing.append(target)
            return match[0]
        return f"{match[1]}#part-{targets[target]}"

    return LINK.sub(replace, text), missing


def picture_hashes(container, content, seen):
    found = []
    resources = container.get("/Resources")
    pictures = resources.get_object().get("/XObject") if resources else None
    for name, reference in (pictures.get_object() if pictures else {}).items():
        if name.encode() not in content:
            continue
        key = getattr(reference, "idnum", None) or id(reference)
        if key not in seen:
            seen[key] = ""
            picture = reference.get_object()
            data = picture._data
            data = data.encode("utf-8", "surrogateescape") if isinstance(data, str) else data
            inner = b""
            if picture.get("/Subtype") == "/Form":
                inner = picture.get_data()
            nested = "".join(picture_hashes(picture, inner, seen)) if inner else ""
            seen[key] = hashlib.sha256(data + nested.encode()).hexdigest()
        found.append(seen[key])
    return found


def page_looks(path):
    try:
        seen, looks = {}, []
        for page in pypdf.PdfReader(path).pages:
            contents = page.get_contents()
            content = contents.get_data() if contents is not None else b""
            drawn = hashlib.sha256(content).hexdigest()
            looks.append(drawn + "".join(picture_hashes(page, content, seen)))
        return looks
    except Exception:
        return None


def pdf_parts(path):
    pages = run_tool("pdftotext", "-layout", "-enc", "UTF-8", path, "-")[0].split("\f")[:-1]
    looks = page_looks(path)
    if looks is None or len(looks) != len(pages):
        looks = [hashlib.sha256(path.read_bytes()).hexdigest()] * len(pages)
    return {
        f"p{number}": Part(page.strip("\n"), digest(f"{page}\n{look}"))
        for number, (page, look) in enumerate(zip(pages, looks), 1)
    }


def source_parts(folder):
    path = find_source(folder)
    if path.suffix == ".pdf":
        parts = pdf_parts(path)
    else:
        parts = {name: Part(text, digest(text)) for name, text in text_parts(path).items()}
    if not parts or path.suffix != ".pdf" and not any(part.text for part in parts.values()):
        raise Problem(f"{path} has no text")
    return parts


def select_pages(parts, pages):
    match = re.fullmatch(r"(\d+)-(\d+)", pages)
    if not match or "p1" not in parts:
        raise Problem("a page range looks like 1-10 and needs a PDF source")
    first, last = int(match[1]), int(match[2])
    if not 1 <= first <= last <= len(parts):
        raise Problem(f"pages {pages} are outside 1-{len(parts)}")
    return [f"p{number}" for number in range(first, last + 1)]


def fill_template(lang, heading, fields, values):
    section = read_language(lang).partition(f"## {heading}\n")[2].partition("\n## ")[0]
    lines = [line for line in section.splitlines() if line.startswith(">")]
    template = "\n".join(lines)
    missing = [field for field in fields if f"{{{field}}}" not in template]
    if missing:
        raise Problem(
            f"languages/{lang}.md needs quoted text under '## {heading}'"
            f" with: {', '.join(missing)}"
        )
    return template.format_map(values)


def language_note(lang, meta, translated):
    values = {**meta, "translated": translated}
    return fill_template(
        lang, "Unofficial translation note", ("url", "license", "translated"), values
    )


def source_reference(lang, meta):
    fields = ("publisher", "title", "url", "accessed")
    quoted = fill_template(lang, "Source reference", fields, meta)
    return "\n".join(line.removeprefix(">").removeprefix(" ") for line in quoted.splitlines())


def get_translation(meta, lang):
    return meta.get("translations", {}).get(lang, {})


def read_translation(folder, lang, translation):
    path = folder / f"{lang}.md"
    if not path.is_file():
        return {}
    text, anchor, reference = path.read_text(encoding="utf-8").partition(REFERENCE_ANCHOR)
    if "reference" in translation and text.strip() and not anchor:
        raise Problem(f"{path} has lost its {REFERENCE_ANCHOR} line; put it back")
    if reference.strip() and digest(reference) != translation.get("reference"):
        raise Problem(
            f"{path}: the source reference at the end was changed by hand;"
            " move your text into a part so nothing is lost"
        )
    pieces = [piece.strip() for piece in ANCHOR.split(text)]
    if pieces[0] and digest(pieces[0]) != translation.get("note"):
        raise Problem(
            f"{path}: the note above the first part was changed by hand, or a part anchor is"
            " damaged; repair the anchor or move the text into a part so nothing is lost"
        )
    names = pieces[1::2]
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        raise Problem(f"{path} has a repeated part anchor: {', '.join(repeated)}")
    return dict(zip(names, pieces[2::2]))


def write_translation(folder, lang, meta, texts):
    translation = meta["translations"][lang]
    note = language_note(lang, meta, translation["translated"])
    translation["note"] = digest(note)
    body = [f'<a id="part-{name}"></a>\n\n{text}' for name, text in texts.items()]
    reference = source_reference(lang, meta)
    translation["reference"] = digest(reference)
    pieces = [note, *body, REFERENCE_ANCHOR, reference]
    (folder / f"{lang}.md").write_text("\n\n".join(pieces) + "\n", encoding="utf-8")
    save_meta(folder, meta)


def match_names(parts, records):
    matches = {
        name: name
        for name, part in parts.items()
        if name in records and records[name]["source"] == part.hash
    }
    unclaimed = {}
    for name, record in records.items():
        if name not in matches:
            unclaimed.setdefault(record["source"], []).append(name)
    for name, part in parts.items():
        if name not in matches and unclaimed.get(part.hash):
            matches[name] = unclaimed[part.hash].pop(0)
    claimed = set(matches.values())
    for name in parts:
        if name not in matches and name in records and name not in claimed:
            matches[name] = name
    return {old: new for new, old in matches.items()}


def load_progress(folder, lang, meta, parts):
    translation = get_translation(meta, lang)
    texts = read_translation(folder, lang, translation)
    records = translation.get("parts", {}) if (folder / f"{lang}.md").is_file() else {}
    names = match_names(parts, records)
    taken = {*parts, *records, *texts}
    for old in [*records, *texts]:
        if old in names:
            continue
        new = old
        if old in names.values():
            number = 1
            while new in taken:
                new = f"{old}-old-{number}"
                number += 1
            taken.add(new)
        names[old] = new
    return (
        {names[old]: record for old, record in records.items()},
        {names[old]: text for old, text in texts.items()},
    )


def part_states(parts, records, texts):
    states = {}
    for name in [*parts, *records, *texts]:
        if name in states:
            continue
        record, text = records.get(name), texts.get(name)
        edited = text is not None if record is None else digest(text or "") != record["text"]
        if name not in parts:
            state = "removed"
        elif record is None or text is None:
            state = "open"
        else:
            state = "done" if record["source"] == parts[name].hash else "changed"
        states[name] = State(state, edited)
    return states


def count_done(states):
    return sum(state.name == "done" for state in states.values())


def done(args):
    meta = load_meta(args.folder)
    check_language(args.lang)
    parts = source_parts(args.folder)
    records, texts = load_progress(args.folder, args.lang, meta, parts)
    states = part_states(parts, records, texts)
    if args.part not in states:
        raise Problem(f"no part {args.part} in the source")
    if states[args.part].edited and not args.replace:
        raise Problem(f"{args.part} was edited by hand; ask, then use --replace")
    text, missing = sys.stdin.read().strip(), []
    if args.part in parts:
        if not text:
            raise Problem("the translation is empty")
        if ANY_ANCHOR.search(text):
            raise Problem("the translation contains a part anchor")
        if any(args.folder.glob("source.md")):
            text, missing = point_links(text, parts)
        texts[args.part] = text
        records[args.part] = {"source": parts[args.part].hash, "text": digest(text)}
    else:
        texts.pop(args.part, None)
        records.pop(args.part, None)
    order = [*(name for name in parts if name in texts), *(n for n in texts if n not in parts)]
    meta.setdefault("translations", {})[args.lang] = {
        "status": "draft",
        "translated": datetime.date.today(),
        "finished": count_done(part_states(parts, records, texts)),
        "total": len(parts),
        "parts": records,
    }
    write_translation(args.folder, args.lang, meta, {name: texts[name] for name in order})
    warning = f"; links without a target: {', '.join(missing)}" if missing else ""
    print(f"OK {args.part} saved in {args.folder / args.lang}.md{warning}")


def plan(args):
    meta = load_meta(args.folder)
    check_language(args.lang)
    parts = source_parts(args.folder)
    if args.show:
        if args.show not in parts:
            raise Problem(f"no part {args.show} in the source")
        print(parts[args.show].text)
        return
    states = part_states(parts, *load_progress(args.folder, args.lang, meta, parts))
    for name in select_pages(parts, args.pages) if args.pages else states:
        length = len(parts[name].text) if name in parts else 0
        print(states[name], name, length, sep="\t")


def describe_progress(folder, lang, meta):
    translation = get_translation(meta, lang)
    status = translation.get("status")
    if status not in ("draft", "reviewed"):
        raise Problem(f"{folder / 'meta.yml'}: status {status} is not draft or reviewed")
    finished, total, outdated = translation["finished"], translation["total"], False
    if any(folder.glob("source.*")):
        parts = source_parts(folder)
        states = part_states(parts, *load_progress(folder, lang, meta, parts))
        finished, total = count_done(states), len(parts)
        outdated = any(state.name in ("changed", "removed") for state in states.values())
    progress = f", {finished} of {total} parts" if finished < total else ""
    return f"{status}{progress}{', outdated' if outdated else ''}"


def index(args):
    topics = {}
    for path in sorted(args.root.glob("*/*/meta.yml")):
        folder = path.parent
        meta = load_meta(folder)
        links = []
        for lang in sorted(meta.get("translations", {})):
            if (folder / f"{lang}.md").is_file():
                target = f"{folder.relative_to(args.root).as_posix()}/{lang}.md"
                links.append(f"[{lang}]({target}) {describe_progress(folder, lang, meta)}")
        cells = [
            f"[{meta['title']}]({meta['url']})",
            meta["publisher"],
            meta["license"],
            "<br>".join(links) or "not started",
        ]
        row = "| " + " | ".join(str(cell).replace("|", "\\|") for cell in cells) + " |"
        topics.setdefault(folder.parent.name, []).append(row)
    lines = ["# Translated documents", ""]
    for topic, rows in topics.items():
        header = ["| Original | Publisher | License | Translations |", "|---|---|---|---|"]
        lines += [f"## {topic}", "", *header, *rows, ""]
    if not topics:
        lines += ["No translations yet.", ""]
    args.root.mkdir(parents=True, exist_ok=True)
    target = args.root / "README.md"
    target.write_text("\n".join(lines), encoding="utf-8")
    print(f"OK {target}: {sum(map(len, topics.values()))} documents")


def language_fonts(lang):
    text = read_language(lang)
    fonts = [re.search(rf"^- {role}: (.+)$", text, re.MULTILINE) for role in ("Headings", "Body")]
    if not all(fonts):
        raise Problem(f"languages/{lang}.md needs '- Headings: <font>' and '- Body: <font>'")
    return Fonts(*(font[1].strip() for font in fonts))


def render(text):
    names = ANY_ANCHOR.findall(text)
    key = digest(text)
    numbers = iter(range(len(names)))
    body = MARKDOWN.render(ANY_ANCHOR.sub(lambda _: f"anchor{key}n{next(numbers)}n", text))
    for number, name in enumerate(names):
        anchor = f'<a id="{html.escape(name)}"></a>'
        body = body.replace(f"<p>anchor{key}n{number}n</p>", anchor)
    body = re.sub(
        r'<ol start="(\d+)">',
        lambda start: f'<ol start="{start[1]}" style="counter-reset: list-item {int(start[1]) - 1}">',
        body,
    )
    return body.replace("<pre>", '<pre lang="en">')


def diagram_fonts(svg, family):
    labels = html.unescape(re.sub(r"<[^>]+>", "", svg))
    letters = sorted({f"{ord(letter):x}" for letter in labels if letter.isprintable()})
    pattern = f":family={family}:charset={' '.join(letters)}"
    files = run_tool("fc-list", "--format", "%{file}\n", pattern)[0].splitlines()
    if not files:
        raise Problem(f"no {family} font file has every letter in the diagram")
    return sorted(files)


def separate_words(text):
    words = tokenize(text)
    return words[0] + "".join(
        WORD_BREAK + word if KHMER_LETTER.match(word) else word for word in words[1:]
    )


def allow_line_breaks(body):
    pieces = re.split(r"(<pre\b.*?</pre>|<code\b.*?</code>|<[^>]+>)", body, flags=re.DOTALL)
    for number in range(0, len(pieces), 2):
        pieces[number] = KHMER_RUN.sub(lambda run: separate_words(run[0]), pieces[number])
    return "".join(pieces)


def draw_diagrams(body, folder, temp, family):
    def draw(match):
        path = folder / unquote(html.unescape(match[1]))
        if not path.is_file():
            return match[0]
        try:
            picture = bytes(
                resvg_py.svg_to_bytes(
                    svg_path=str(path),
                    zoom=PICTURE_ZOOM,
                    skip_system_fonts=True,
                    font_files=diagram_fonts(path.read_text(encoding="utf-8"), family),
                    font_family=family,
                )
            )
        except Problem:
            raise
        except Exception as error:
            raise Problem(f"{path} cannot be drawn: {error}") from error
        target = temp / f"{digest(match[1])}.png"
        target.write_bytes(picture)
        width = int.from_bytes(picture[16:20], "big") // PICTURE_ZOOM
        return f'<img style="width: {width}px" src="{target.as_uri()}"'

    return re.sub(r'<img src="([^":]+\.svg)"', draw, body)


def has_local_script(body):
    headings = re.findall(r"<h[1-6][^>]*>(.*?)</h[1-6]>", body, re.DOTALL)
    text = html.unescape(re.sub(r"<[^>]+>", "", "".join(headings)))
    return any(character.isalpha() and ord(character) > 0x24F for character in text)


def check_pdf(path, url, fonts, wanted):
    rows = [line.split() for line in run_tool("pdffonts", path)[0].splitlines()[2:]]
    embedded = {row[0].split("+")[-1] for row in rows if row[-5] == "yes"}
    prefixes = {font: font.replace(" ", "-") for font in fonts}
    failures = [
        f"font {font} is not embedded"
        for font in wanted
        if not any(name.startswith(prefixes[font]) for name in embedded)
    ]
    if unquote(url) not in unquote(run_tool("pdfinfo", "-url", path)[0]):
        failures.append("the source link is missing")
    if failures:
        raise Problem(f"PDF check: {'; '.join(failures)}")
    return sorted(name for name in embedded if not name.startswith(tuple(prefixes.values())))


def pdf(args):
    meta = load_meta(args.folder)
    check_language(args.lang)
    translation = get_translation(meta, args.lang)
    texts = read_translation(args.folder, args.lang, translation)
    if not texts:
        raise Problem(f"{args.folder} has no {args.lang} translation yet")
    write_translation(args.folder, args.lang, meta, texts)
    source = args.folder / f"{args.lang}.md"
    fonts = language_fonts(args.lang)
    body = render(source.read_text(encoding="utf-8"))
    template = Template((SKILL / "templates/document.html").read_text(encoding="utf-8"))
    target = args.folder / f"{args.lang}.pdf"
    with tempfile.TemporaryDirectory() as temp:
        draft, printed = Path(temp) / "page.html", Path(temp) / "page.pdf"
        page = template.substitute(
            lang=args.lang,
            title=html.escape(str(meta["title"])),
            heading_font=fonts.heading,
            body_font=fonts.body,
            body=draw_diagrams(allow_line_breaks(body), args.folder, Path(temp), fonts.body),
        )
        draft.write_text(page, encoding="utf-8")
        base = f"{args.folder.resolve()}/"
        errors = run_tool("weasyprint", "-u", base, draft, printed)[1]
        images = [line for line in errors.splitlines() if "Failed to load image" in line]
        if images:
            raise Problem("; ".join(images))
        wanted = fonts if has_local_script(body) else [fonts.body]
        others = check_pdf(printed, str(meta["url"]), fonts, wanted)
        preview = Path(tempfile.mkdtemp()) / "page1"
        run_tool("pdftoppm", "-png", "-singlefile", "-r", "60", printed, preview)
        shutil.copyfile(printed, target)
    print(f"OK {target}; other fonts: {', '.join(others) or 'none'}; page 1: {preview}.png")


def read_setting(name):
    if name in os.environ:
        return os.environ[name].strip()
    path = Path(".env")
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    found = re.search(rf"^(?:export )?{name}=(.*)$", text, re.MULTILINE)
    return found[1].strip().strip("\"'") if found else ""


def telegram_url():
    override = os.environ.get("TELEGRAM_API_URL")
    if override is None:
        return TELEGRAM_API
    if not re.fullmatch(r"http://127\.0\.0\.1:\d+", override):
        raise Problem("TELEGRAM_API_URL is for tests and must be http://127.0.0.1:<port>")
    return override


def call_telegram(token, method, fields, document=None):
    boundary = uuid.uuid4().hex
    body = b""
    for name, value in fields.items():
        head = f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n'
        body += f"{head}{value}\r\n".encode()
    if document:
        name, content = document
        body += (
            f'--{boundary}\r\nContent-Disposition: form-data; name="document";'
            f' filename="{name}"\r\nContent-Type: application/pdf\r\n\r\n'
        ).encode()
        body += content + b"\r\n"
    body += f"--{boundary}--\r\n".encode()
    request = urllib.request.Request(
        f"{telegram_url()}/bot{token}/{method}",
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    try:
        with urllib.request.urlopen(request, timeout=TELEGRAM_TIMEOUT) as response:
            return json.load(response)["result"]
    except urllib.error.HTTPError as error:
        try:
            reason = json.load(error)["description"]
        except (ValueError, KeyError, TypeError):
            reason = f"HTTP {error.code}"
    except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError) as error:
        reason = f"{error}; check the chat before trying again"
    raise Problem(f"Telegram {method}: {reason}".replace(token, "<token>"))


def read_private_pdf(folder, lang):
    if not folder.is_relative_to(Path("private").resolve()):
        raise Problem(f"{folder} is not inside private/")
    path, translation = folder / f"{lang}.pdf", folder / f"{lang}.md"
    if path.is_symlink():
        raise Problem(f"{path} is a link to another file")
    rebuild = f"build it with docs.py pdf {folder} {lang}"
    if not path.is_file() or not translation.is_file():
        raise Problem(f"{path} or its translation is missing; {rebuild}")
    if path.stat().st_mtime < translation.stat().st_mtime:
        raise Problem(f"{path} is older than {translation.name}; {rebuild}")
    content = path.read_bytes()
    if len(content) > TELEGRAM_LIMIT:
        raise Problem(f"{path} is over Telegram's 50 MB limit for bots")
    source = folder / "source.pdf"
    if source.is_file() and source.read_bytes() == content:
        raise Problem(f"{path} is a copy of source.pdf")
    return content


def read_telegram_settings():
    token, chat_id = read_setting("TELEGRAM_BOT_TOKEN"), read_setting("TELEGRAM_CHAT_ID")
    if not re.fullmatch(r"\d+:[\w-]+", token, re.ASCII):
        raise Problem("TELEGRAM_BOT_TOKEN is missing or malformed in .env")
    if not re.fullmatch(r"-?\d+", chat_id, re.ASCII):
        raise Problem("TELEGRAM_CHAT_ID is missing in .env or is not a number")
    return token, chat_id


def check_private_chat(token, chat_id):
    chat = call_telegram(token, "getChat", {"chat_id": chat_id})
    title = chat.get("title") or chat.get("first_name") or chat_id
    signs = [sign for sign in OPEN_CHAT_SIGNS if chat.get(sign)]
    if chat["type"] != "private" and signs:
        raise Problem(f"{title} is open to outsiders: the {chat['type']} has {', '.join(signs)}")
    return f"{title} ({chat['type']})"


def confirm(question):
    try:
        return input(question).strip().lower() == "yes"
    except EOFError:
        return False


def name_upload(title, lang):
    safe = " ".join(re.sub(r'[\x00-\x1f\x7f/\\:*?"<>|]', " ", title).split())
    return f"{safe[:FILE_TITLE_LIMIT].strip()}-{FILE_SUFFIXES.get(lang, lang)}.pdf"


def telegram(args):
    check_language(args.lang)
    folder = args.folder.resolve()
    content = read_private_pdf(folder, args.lang)
    meta = load_meta(folder)
    token, chat_id = read_telegram_settings()
    name = name_upload(str(meta["title"]), args.lang)
    caption = (
        f"{str(meta['title'])[:TITLE_LIMIT]}\nUnofficial translation ({args.lang})."
        f" Status: {describe_progress(folder, args.lang, meta)}"
    )
    chat = check_private_chat(token, chat_id)
    print(f"File: {name}, {len(content) / 1024:.0f} KB\nChat: {chat}\nCaption: {caption}")
    if not confirm("Everyone in this chat gets a copy. Type yes to send: "):
        raise Problem(f"{name} was not sent")
    fields = {"chat_id": chat_id, "caption": caption}
    call_telegram(token, "sendDocument", fields, (name, content))
    print(f"\nOK {name} sent to {chat}")


def main():
    parser = argparse.ArgumentParser(prog="docs.py")
    commands = parser.add_subparsers(required=True)

    document = argparse.ArgumentParser(add_help=False)
    document.add_argument("folder", type=Path)
    document.add_argument("lang")

    command = commands.add_parser("plan", parents=[document])
    command.add_argument("pages", nargs="?")
    command.add_argument("--show")
    command.set_defaults(run=plan)

    command = commands.add_parser("done", parents=[document])
    command.add_argument("part")
    command.add_argument("--replace", action="store_true")
    command.set_defaults(run=done)

    command = commands.add_parser("index")
    command.add_argument("root", type=Path, nargs="?", default=Path("docs"))
    command.set_defaults(run=index)

    command = commands.add_parser("pdf", parents=[document])
    command.set_defaults(run=pdf)

    command = commands.add_parser("telegram", parents=[document])
    command.set_defaults(run=telegram)

    args = parser.parse_args()
    try:
        args.run(args)
    except Problem as problem:
        sys.exit(f"FAIL {problem}")


if __name__ == "__main__":
    main()
