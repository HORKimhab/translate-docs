import shutil

from conftest import finish, run


def index(doc):
    root = doc.parent.parent
    result = run("index", root)
    return result, (root / "README.md").read_text() if result.returncode == 0 else ""


def test_list_shows_source_license_and_progress(doc):
    finish(doc, "guide", "មួយ")
    result, text = index(doc)
    assert result.returncode == 0, result.stderr
    assert "[Health Guide](https://example.org/health)" in text
    assert "CC BY 4.0" in text
    assert "[km](health/health-guide/km.md) draft, 1 of 3 parts" in text


def test_reviewed_translation_is_shown_as_reviewed(doc):
    for part in ("guide", "wash-hands", "drink-water"):
        finish(doc, part, "អត្ថបទ")
    meta = doc / "meta.yml"
    meta.write_text(meta.read_text().replace("status: draft", "status: reviewed"))
    assert "[km](health/health-guide/km.md) reviewed |" in index(doc)[1]


def test_every_document_is_listed_under_its_topic(doc):
    other = doc.parent.parent / "law" / "labour-law"
    shutil.copytree(doc, other)
    meta = other / "meta.yml"
    meta.write_text(meta.read_text().replace("Health Guide", "Labour | Law"))
    text = index(doc)[1]
    assert text.index("## health") < text.index("Health Guide") < text.index("## law")
    assert "Labour \\| Law" in text


def test_unknown_status_stops(doc):
    finish(doc, "guide", "មួយ")
    meta = doc / "meta.yml"
    meta.write_text(meta.read_text().replace("status: draft", "status: perfect"))
    result, _ = index(doc)
    assert result.returncode == 1
    assert "perfect" in result.stderr


def test_empty_collection_still_makes_a_list(tmp_path):
    root = tmp_path / "docs"
    assert run("index", root).returncode == 0
    assert "No translations yet" in (root / "README.md").read_text()


def test_changed_source_is_shown_as_outdated(doc):
    for part in ("guide", "wash-hands", "drink-water"):
        finish(doc, part, "អត្ថបទ")
    source = doc / "source.md"
    source.write_text(source.read_text().replace("20 seconds", "30 seconds"))
    assert "draft, 2 of 3 parts, outdated" in index(doc)[1]


def test_removed_parts_do_not_count_as_finished(doc):
    finish(doc, "guide", "មួយ")
    finish(doc, "wash-hands", "ពីរ")
    source = doc / "source.md"
    source.write_text(source.read_text().replace("## Wash hands\n\nUse soap for 20 seconds.\n\n", ""))
    assert "draft, 1 of 2 parts, outdated" in index(doc)[1]


def test_progress_is_listed_without_the_private_source(doc):
    finish(doc, "guide", "មួយ")
    (doc / "source.md").unlink()
    assert "draft, 1 of 3 parts" in index(doc)[1]
