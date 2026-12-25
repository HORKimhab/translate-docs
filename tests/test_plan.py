import os
import struct
import subprocess
import sys
import zlib

import pytest
from conftest import SCRIPT, SOURCE, finish, run, states


def test_new_document_lists_every_section_as_open(doc):
    result = run("plan", doc, "km")
    assert result.returncode == 0, result.stderr
    assert states(result) == [("open", "guide"), ("open", "wash-hands"), ("open", "drink-water")]


def test_show_prints_the_source_text_of_one_part(doc):
    result = run("plan", doc, "km", "--show", "wash-hands")
    assert result.stdout.strip() == "## Wash hands\n\nUse soap for 20 seconds."


def test_headings_inside_code_blocks_do_not_split(doc):
    (doc / "source.md").write_text("# Setup\n\n```sh\n# not a heading\nls\n```\n")
    assert states(run("plan", doc, "km")) == [("open", "setup")]


def test_repeated_headings_get_distinct_parts(doc):
    (doc / "source.md").write_text("## Notes\n\na\n\n## Notes\n\nb\n")
    assert states(run("plan", doc, "km")) == [("open", "notes"), ("open", "notes-2")]


def test_written_heading_id_is_left_out_of_the_part_name(doc):
    (doc / "source.md").write_text("## Clean water {#water}\n\na\n")
    assert states(run("plan", doc, "km")) == [("open", "clean-water")]


def test_long_text_without_headings_is_split(doc):
    (doc / "source.md").unlink()
    (doc / "source.txt").write_text("\n\n".join(["word " * 400] * 10))
    assert len(states(run("plan", doc, "km"))) > 1


def test_unsupported_language_names_the_supported_ones(doc):
    result = run("plan", doc, "xx")
    assert result.returncode == 1
    assert "km" in result.stderr


def test_missing_license_stops(doc):
    meta = doc / "meta.yml"
    meta.write_text(meta.read_text().replace("license: CC BY 4.0\n", ""))
    result = run("plan", doc, "km")
    assert result.returncode == 1
    assert "license" in result.stderr


def test_no_derivatives_license_stops(doc):
    meta = doc / "meta.yml"
    meta.write_text(meta.read_text().replace("CC BY 4.0", "CC BY-NC-ND 4.0"))
    result = run("plan", doc, "km")
    assert result.returncode == 1
    assert "translations" in result.stderr


def test_page_range_selects_pdf_pages(pdf_doc):
    assert states(run("plan", pdf_doc, "km", "2-3")) == [("open", "p2"), ("open", "p3")]


def test_page_range_outside_the_pdf_stops(pdf_doc):
    assert run("plan", pdf_doc, "km", "2-9").returncode == 1


def test_source_is_untouched(doc):
    run("plan", doc, "km")
    assert (doc / "source.md").read_text() == SOURCE


def test_inserted_section_leaves_the_others_done(doc):
    source = doc / "source.md"
    source.write_text("## Notes\n\na\n\n## Notes\n\nb\n")
    finish(doc, "notes", "ក")
    finish(doc, "notes-2", "ខ")
    source.write_text("## Notes\n\nnew\n\n## Notes\n\na\n\n## Notes\n\nb\n")
    assert states(run("plan", doc, "km")) == [
        ("open", "notes"),
        ("done", "notes-2"),
        ("done", "notes-3"),
    ]
    finish(doc, "notes", "ថ្មី")
    text = (doc / "km.md").read_text()
    assert text.index("ថ្មី") < text.index("ក\n") < text.index("ខ\n")
    assert {state for state, _ in states(run("plan", doc, "km"))} == {"done"}


def test_changed_picture_on_a_pdf_page_is_reported(doc):
    (doc / "source.md").unlink()

    def draw(colour):
        page = doc / "page.html"
        page.write_text(f'<p>Same</p><div style="height:99px;background:{colour}"></div>')
        subprocess.run(["weasyprint", "-q", page, doc / "source.pdf"], check=True)
        page.unlink()

    draw("red")
    finish(doc, "p1", "ដូចគ្នា")
    assert states(run("plan", doc, "km")) == [("done", "p1")]
    draw("blue")
    assert states(run("plan", doc, "km")) == [("changed", "p1")]


def test_deleted_translation_opens_every_part(doc):
    finish(doc, "guide", "មួយ")
    (doc / "km.md").unlink()
    assert {state for state, _ in states(run("plan", doc, "km"))} == {"open"}


def test_all_rights_reserved_stops(doc):
    meta = doc / "meta.yml"
    meta.write_text(meta.read_text().replace("CC BY 4.0", "All rights reserved"))
    assert run("plan", doc, "km").returncode == 1


def test_missing_pdf_tool_is_named(pdf_doc, tmp_path):
    result = subprocess.run(
        [sys.executable, SCRIPT, "plan", pdf_doc, "km"],
        env={**os.environ, "PATH": str(tmp_path)},
        capture_output=True,
        text=True,
    )
    assert "FAIL pdftotext is missing" in result.stderr


def write_png(path, colour):
    def chunk(kind, data):
        checksum = struct.pack(">I", zlib.crc32(kind + data))
        return struct.pack(">I", len(data)) + kind + data + checksum

    header = struct.pack(">IIBBBBB", 8, 8, 8, 2, 0, 0, 0)
    rows = (b"\0" + bytes(colour) * 8) * 8
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", header)
        + chunk(b"IDAT", zlib.compress(rows))
        + chunk(b"IEND", b"")
    )


def test_changed_scan_is_reported_for_its_page_only(doc, tmp_path):
    (doc / "source.md").unlink()
    page = tmp_path / "page.html"
    page.write_text('<img src="a.png"><p style="break-before: page"><img src="b.png"></p>')

    def scan(second):
        write_png(tmp_path / "a.png", (255, 0, 0))
        write_png(tmp_path / "b.png", second)
        subprocess.run(["weasyprint", "-q", page, doc / "source.pdf"], check=True)

    scan((0, 255, 0))
    finish(doc, "p1", "មួយ")
    finish(doc, "p2", "ពីរ")
    scan((0, 0, 255))
    assert states(run("plan", doc, "km")) == [("done", "p1"), ("changed", "p2")]


def set_license(doc, name):
    meta = doc / "meta.yml"
    meta.write_text(meta.read_text().replace("CC BY 4.0", name))


@pytest.mark.parametrize(
    "name", ["None", "No license stated", "not specified", "CC_BY_ND", "without written permission"]
)
def test_unusable_license_stops(doc, name):
    set_license(doc, name)
    assert run("plan", doc, "km").returncode == 1


@pytest.mark.parametrize(
    "name", ["CC BY-ND 4.0, written permission from WHO", "CC BY-NC-SA 3.0 IGO", "Public domain"]
)
def test_usable_license_is_accepted(doc, name):
    set_license(doc, name)
    assert run("plan", doc, "km").returncode == 0


def test_underlined_headings_split(doc):
    (doc / "source.md").write_text("Guide\n=====\n\na\n\nWater\n-----\n\nb\n")
    assert states(run("plan", doc, "km")) == [("open", "guide"), ("open", "water")]


def test_inline_code_line_does_not_hide_later_headings(doc):
    (doc / "source.md").write_text("# One\n\n```x``` runs\n\n# Two\n\nb\n")
    assert states(run("plan", doc, "km")) == [("open", "one"), ("open", "two")]


def test_front_matter_is_not_a_heading(doc):
    (doc / "source.md").write_text("---\ntitle: Guide\n---\n\n# One\n\na\n")
    assert states(run("plan", doc, "km")) == [("open", "text"), ("open", "one")]


def show_all(doc):
    names = [name for _, name in states(run("plan", doc, "km"))]
    return [run("plan", doc, "km", "--show", name).stdout.strip() for name in names]


def test_long_text_without_blank_lines_is_split_without_loss(doc):
    (doc / "source.md").unlink()
    text = " ".join(f"Sentence number {number} ends here." for number in range(900))
    (doc / "source.txt").write_text(text)
    shown = show_all(doc)
    assert len(shown) > 1
    assert " ".join(shown).split() == text.split()


@pytest.mark.parametrize("name", ["source.txt", "source.md"])
def test_inserted_paragraph_keeps_most_of_a_long_section(doc, name):
    (doc / "source.md").unlink()
    source = doc / name
    paragraphs = [f"Paragraph {number}. " + f"word{number} " * 150 for number in range(40)]
    source.write_text("\n\n".join(paragraphs))
    names = [part for _, part in states(run("plan", doc, "km"))]
    for part in names:
        finish(doc, part, f"អត្ថបទ {part}")
    source.write_text("\n\n".join(["A new first paragraph. " * 30, *paragraphs]))
    after = [state for state, _ in states(run("plan", doc, "km"))]
    assert after.count("done") >= len(names) - 3
