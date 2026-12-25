import shutil
import subprocess
import sys

import yaml
from conftest import SCRIPT, finish, run, states


def test_finished_part_is_not_open_again(doc):
    result = finish(doc, "wash-hands", "## លាងដៃ\n\nប្រើសាប៊ូ ២០ វិនាទី។")
    assert result.returncode == 0, result.stderr
    assert states(run("plan", doc, "km")) == [
        ("open", "guide"),
        ("done", "wash-hands"),
        ("open", "drink-water"),
    ]


def test_parts_are_saved_in_source_order(doc):
    finish(doc, "drink-water", "## ផឹកទឹក")
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    text = (doc / "km.md").read_text()
    assert text.index("# មគ្គុទ្ទេសក៍") < text.index("## ផឹកទឹក")


def test_translation_carries_source_and_license(doc):
    finish(doc, "guide", "# មគ្គុទ្ទេសក៍")
    text = (doc / "km.md").read_text()
    assert "https://example.org/health" in text
    assert "CC BY 4.0" in text
    assert "មិនមែនជាការបកប្រែផ្លូវការ" in text


def test_only_the_changed_part_is_reported(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    finish(doc, "drink-water", "ផឹកទឹក")
    source = doc / "source.md"
    source.write_text(source.read_text().replace("20 seconds", "30 seconds"))
    assert states(run("plan", doc, "km")) == [
        ("open", "guide"),
        ("changed", "wash-hands"),
        ("done", "drink-water"),
    ]


def test_manual_edit_is_reported_and_kept(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    translation = doc / "km.md"
    translation.write_text(translation.read_text().replace("លាងដៃ", "លាងដៃឱ្យស្អាត"))
    assert ("done,edited", "wash-hands") in states(run("plan", doc, "km"))
    refused = finish(doc, "wash-hands", "អត្ថបទថ្មី")
    assert refused.returncode == 1
    assert "លាងដៃឱ្យស្អាត" in translation.read_text()


def test_other_parts_keep_manual_edits(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    translation = doc / "km.md"
    translation.write_text(translation.read_text().replace("លាងដៃ", "លាងដៃឱ្យស្អាត"))
    finish(doc, "drink-water", "ផឹកទឹក")
    assert "លាងដៃឱ្យស្អាត" in translation.read_text()
    assert ("done,edited", "wash-hands") in states(run("plan", doc, "km"))


def test_replace_overwrites_a_manual_edit(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    translation = doc / "km.md"
    translation.write_text(translation.read_text().replace("លាងដៃ", "កែដោយដៃ"))
    assert finish(doc, "wash-hands", "អត្ថបទថ្មី", "--replace").returncode == 0
    assert "កែដោយដៃ" not in translation.read_text()


def test_existing_translation_without_records_is_kept(doc):
    (doc / "km.md").write_text("សរសេរដោយដៃ")
    assert finish(doc, "guide", "ថ្មី").returncode == 1
    assert (doc / "km.md").read_text() == "សរសេរដោយដៃ"


def test_new_work_returns_a_reviewed_translation_to_draft(doc):
    finish(doc, "guide", "មួយ")
    meta = doc / "meta.yml"
    assert yaml.safe_load(meta.read_text())["translations"]["km"]["status"] == "draft"
    meta.write_text(meta.read_text().replace("status: draft", "status: reviewed"))
    finish(doc, "wash-hands", "ពីរ")
    assert yaml.safe_load(meta.read_text())["translations"]["km"]["status"] == "draft"


def test_part_removed_from_the_source_is_reported_then_removed(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    source = doc / "source.md"
    source.write_text(source.read_text().split("## Wash hands")[0])
    assert ("removed", "wash-hands") in states(run("plan", doc, "km"))
    assert finish(doc, "wash-hands", "").returncode == 0
    assert "លាងដៃ" not in (doc / "km.md").read_text()


def test_empty_translation_is_refused(doc):
    assert finish(doc, "guide", "  \n").returncode == 1


def test_unknown_part_is_refused(doc):
    assert finish(doc, "nope", "x").returncode == 1


def test_stripped_anchors_never_lose_the_translation(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    (doc / "km.md").write_text("លាងដៃ")
    assert finish(doc, "guide", "ថ្មី").returncode == 1
    assert (doc / "km.md").read_text() == "លាងដៃ"


def test_work_continues_after_the_only_part_is_removed(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    source = doc / "source.md"
    source.write_text(source.read_text().split("## Wash hands")[0])
    finish(doc, "wash-hands", "")
    assert finish(doc, "guide", "ថ្មី").returncode == 0


def refuses_and_keeps(doc, part, words):
    result = finish(doc, part, "ថ្មី")
    assert result.returncode == 1
    assert words in (doc / "km.md").read_text()


def test_text_above_the_first_part_is_kept(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    translation = doc / "km.md"
    translation.write_text("បុព្វកថា\n\n" + translation.read_text())
    refuses_and_keeps(doc, "guide", "បុព្វកថា")


def test_part_with_a_damaged_anchor_is_kept(doc):
    finish(doc, "guide", "មួយ")
    finish(doc, "wash-hands", "លាងដៃ")
    translation = doc / "km.md"
    translation.write_text(translation.read_text().replace('part-guide"></a>', 'part-guide"></a> '))
    refuses_and_keeps(doc, "drink-water", "មួយ")


def test_duplicate_anchor_is_refused(doc):
    finish(doc, "guide", "មួយ")
    translation = doc / "km.md"
    translation.write_text(translation.read_text() + '\n<a id="part-guide"></a>\n\nពីរ\n')
    refuses_and_keeps(doc, "wash-hands", "មួយ")


def test_handwritten_file_after_the_only_part_is_removed_is_kept(doc):
    finish(doc, "wash-hands", "លាងដៃ")
    source = doc / "source.md"
    source.write_text(source.read_text().split("## Wash hands")[0])
    finish(doc, "wash-hands", "")
    (doc / "km.md").write_text("សរសេរដោយដៃ")
    refuses_and_keeps(doc, "guide", "សរសេរដោយដៃ")


def test_language_file_without_a_note_is_refused(doc, tmp_path):
    skill = tmp_path / "skill"
    shutil.copytree(SCRIPT.parent.parent, skill)
    (skill / "languages" / "fr.md").write_text("# French\n")
    result = subprocess.run(
        [sys.executable, skill / "scripts/docs.py", "done", doc, "fr", "guide"],
        input="Bonjour",
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert not (doc / "fr.md").exists()


def test_internal_links_point_to_the_translated_part(doc):
    source = doc / "source.md"
    source.write_text(source.read_text() + "\n### Clean water\n\nBoil it.\n")
    result = finish(doc, "guide", "# ក\n\n[ទឹក](#drink-water) [ស្អាត](#clean-water) [ផ្សេង](#gone)")
    text = (doc / "km.md").read_text()
    assert text.count("](#part-drink-water)") == 2
    assert "](#gone)" in text
    assert "gone" in result.stdout
    assert ("done", "guide") in states(run("plan", doc, "km"))


def test_links_reach_a_heading_with_a_written_id(doc):
    source = doc / "source.md"
    source.write_text(source.read_text() + "\n### Further notes {#notes}\n\nBoil it.\n")
    result = finish(doc, "guide", "# ក\n\n[ទឹក](#notes)")
    assert "](#part-drink-water)" in (doc / "km.md").read_text()
    assert "without a target" not in result.stdout
