import re
import subprocess

from conftest import finish, run


def pdf_text(path):
    return subprocess.run(["pdftotext", path, "-"], capture_output=True, text=True).stdout


def test_pdf_has_khmer_fonts_and_source_link(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍\n\nរក្សាសុខភាព។")
    result = run("pdf", doc, "km")
    assert result.returncode == 0, result.stderr
    pdf = doc / "km.pdf"
    fonts = subprocess.run(["pdffonts", pdf], capture_output=True, text=True).stdout
    links = subprocess.run(["pdfinfo", "-url", pdf], capture_output=True, text=True).stdout
    assert "Bayon" in fonts and "Battambang" in fonts
    assert "https://example.org/health" in links
    assert "CC BY 4.0" in pdf_text(pdf)


def test_missing_license_note_stops(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    translation = doc / "km.md"
    translation.write_text(translation.read_text().replace("CC BY 4.0", ""))
    result = run("pdf", doc, "km")
    assert result.returncode == 1
    assert "note" in result.stderr
    assert not (doc / "km.pdf").exists()


def test_raw_html_is_shown_as_text(doc):
    finish(doc, "guide", '# ក\n\n<div>RAWTEXT</div>\n\nខ <b>INLINE</b>')
    assert run("pdf", doc, "km").returncode == 0
    text = pdf_text(doc / "km.pdf")
    assert "<div>RAWTEXT</div>" in text
    assert "<b>INLINE</b>" in text


def test_untranslated_document_stops(doc):
    assert run("pdf", doc, "km").returncode == 1


def test_corrected_title_reaches_the_note(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    meta = doc / "meta.yml"
    meta.write_text(meta.read_text().replace("Health Guide", "Better Guide"))
    assert run("pdf", doc, "km").returncode == 0
    assert "Better Guide" in (doc / "km.md").read_text()
    assert "Better Guide" in pdf_text(doc / "km.pdf")


def test_latin_heading_is_accepted(doc):
    finish(doc, "guide", "# GitHub\n\nអត្ថបទ")
    result = run("pdf", doc, "km")
    assert result.returncode == 0, result.stderr


def test_missing_image_stops(doc):
    finish(doc, "guide", "# ក\n\n![រូប](images/none.png)")
    result = run("pdf", doc, "km")
    assert result.returncode == 1
    assert "none.png" in result.stderr


def left_edge(path, word):
    boxes = subprocess.run(["pdftotext", "-bbox", path, "-"], capture_output=True, text=True).stdout
    return float(re.search(rf'xMin="([\d.]+)"[^>]*>{word}</word>', boxes)[1])


def test_lists_keep_their_structure(doc):
    finish(doc, "guide", "# ក\n\n- outer\n  - inner\n\nSteps:\n1. one\n2. two")
    assert run("pdf", doc, "km").returncode == 0
    pdf = doc / "km.pdf"
    assert left_edge(pdf, "inner") > left_edge(pdf, "outer") + 5
    lines = [line.strip() for line in pdf_text(pdf).splitlines()]
    assert "Steps:" in lines
    assert "Steps: 1. one 2. two" not in lines


def test_internal_links_work_in_the_pdf(doc):
    finish(doc, "guide", "# ក\n\n[ទឹក](#drink-water)")
    finish(doc, "drink-water", "## ផឹកទឹក")
    assert run("pdf", doc, "km").returncode == 0
    targets = subprocess.run(
        ["pdfinfo", "-dests", doc / "km.pdf"], capture_output=True, text=True
    ).stdout
    assert "part-drink-water" in targets


def test_code_keeps_its_indentation(doc):
    finish(doc, "guide", "# ក\n\n```c\nfor\n    BRACE\n    {\n```")
    assert run("pdf", doc, "km").returncode == 0
    pdf = doc / "km.pdf"
    assert abs(left_edge(pdf, "{") - left_edge(pdf, "BRACE")) < 1


def test_svg_diagram_becomes_a_picture(doc):
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="50"><text y="20">ប្លុក</text></svg>'
    (doc / "a b.svg").write_text(svg)
    finish(doc, "guide", "# ក\n\n![ប្លុក](<a b.svg>)")
    result = run("pdf", doc, "km")
    assert result.returncode == 0, result.stderr
    pictures = subprocess.run(
        ["pdfimages", "-list", doc / "km.pdf"], capture_output=True, text=True
    ).stdout.splitlines()[2:]
    assert {tuple(line.split()[3:5]) for line in pictures} == {("600", "150")}
    pixels_per_inch = int(pictures[0].split()[12])
    assert pixels_per_inch > 250


def test_diagram_with_letters_the_font_lacks_stops(doc):
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="50"><text y="20">漢字</text></svg>'
    (doc / "a.svg").write_text(svg)
    finish(doc, "guide", "# ក\n\n![ក](a.svg)")
    result = run("pdf", doc, "km")
    assert result.returncode == 1
    assert "font" in result.stderr


def test_khmer_paragraphs_fill_both_margins(doc):
    sentence = "ទោះបីប្រព័ន្ធនេះដំណើរការបានល្អគ្រប់គ្រាន់សម្រាប់ប្រតិបត្តិការភាគច្រើនក៏ដោយ វានៅតែមានចំណុចខ្សោយ។ "
    finish(doc, "guide", "# ក\n\n" + sentence * 8)
    before = (doc / "km.md").read_text()
    assert run("pdf", doc, "km").returncode == 0
    layout = subprocess.run(
        ["pdftotext", "-bbox-layout", doc / "km.pdf", "-"], capture_output=True, text=True
    ).stdout
    lines = {}
    for top, right in re.findall(r'<line xMin="[\d.]+" yMin="([\d.]+)" xMax="([\d.]+)"', layout):
        lines[float(top)] = max(lines.get(float(top), 0), float(right))
    paragraph = [right for top, right in sorted(lines.items()) if top > 200][:5]
    assert len(paragraph) == 5
    assert min(paragraph) > 530
    assert (doc / "km.md").read_text() == before


def test_list_keeps_its_first_number(doc):
    finish(doc, "guide", "# ក\n\n4. ខ្យល់\n5. ទឹក")
    assert run("pdf", doc, "km").returncode == 0
    text = pdf_text(doc / "km.pdf")
    assert "៤." in text and "៥." in text
    assert "១." not in text
