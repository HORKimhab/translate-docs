import subprocess

from conftest import finish, run, states

ANCHOR = '<a id="source-reference"></a>'


def test_translation_ends_with_a_reference_to_the_original(doc):
    finish(doc, "drink-water", "ផឹកទឹក")
    finish(doc, "guide", "មគ្គុទ្ទេសក៍")
    text = (doc / "km.md").read_text()
    assert text.count(ANCHOR) == 1
    body, reference = text.split(ANCHOR)
    assert "ផឹកទឹក" in body
    assert "Example Health" in reference
    assert "Health Guide" in reference
    assert "https://example.org/health" in reference
    assert "2026-12-25" in reference


def test_reference_does_not_count_as_a_manual_edit(doc):
    finish(doc, "drink-water", "ផឹកទឹក")
    assert ("done", "drink-water") in states(run("plan", doc, "km"))


def test_corrected_publisher_reaches_the_reference(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    meta = doc / "meta.yml"
    meta.write_text(meta.read_text().replace("Example Health", "Better Health"))
    assert run("pdf", doc, "km").returncode == 0
    reference = (doc / "km.md").read_text().split(ANCHOR)[1]
    assert "Better Health" in reference


def test_older_translation_gets_its_reference(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    path, meta = doc / "km.md", doc / "meta.yml"
    path.write_text(path.read_text().split(ANCHOR)[0])
    lines = meta.read_text().splitlines(keepends=True)
    meta.write_text("".join(line for line in lines if not line.strip().startswith("reference:")))
    result = run("pdf", doc, "km")
    assert result.returncode == 0, result.stderr
    assert path.read_text().count(ANCHOR) == 1


def test_text_added_after_the_reference_is_kept(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    path = doc / "km.md"
    path.write_text(path.read_text() + "\nសរសេរដោយដៃ\n")
    assert finish(doc, "wash-hands", "លាងដៃ").returncode == 1
    assert "សរសេរដោយដៃ" in path.read_text()


def test_damaged_reference_anchor_stops(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    path = doc / "km.md"
    path.write_text(path.read_text().replace(ANCHOR, ""))
    before = path.read_text()
    assert run("pdf", doc, "km").returncode == 1
    assert path.read_text() == before


def test_pdf_prints_the_reference(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    assert run("pdf", doc, "km").returncode == 0
    text = subprocess.run(
        ["pdftotext", doc / "km.pdf", "-"], capture_output=True, text=True
    ).stdout
    assert " ".join(text.split()).count("Example Health") == 2
    assert "source-reference" not in text


def test_reference_is_written_in_english(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    citation = (doc / "km.md").read_text().strip().splitlines()[-1]
    link = "[https://example.org/health](https://example.org/health)"
    assert citation == f'Example Health, "Health Guide," {link}, accessed 2026-12-25.'
