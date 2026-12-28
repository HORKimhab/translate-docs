import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / ".claude/skills/translate/scripts/docs.py"

SOURCE = """# Guide

Stay healthy.

## Wash hands

Use soap for 20 seconds.

## Drink water

Drink 2 litres.
"""

META = """title: Health Guide
url: https://example.org/health
publisher: Example Health
license: CC BY 4.0
accessed: 2026-12-25
"""


def run(*args, stdin=None, **options):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)],
        input=stdin,
        capture_output=True,
        text=True,
        **options,
    )


@pytest.fixture
def doc(tmp_path):
    folder = tmp_path / "docs" / "health" / "health-guide"
    folder.mkdir(parents=True)
    (folder / "source.md").write_text(SOURCE)
    (folder / "meta.yml").write_text(META)
    return folder


@pytest.fixture
def pdf_doc(doc):
    (doc / "source.md").unlink()
    html = doc / "source.html"
    html.write_text(
        "<p>One</p>"
        + "".join(f'<p style="break-before: page">{word}</p>' for word in ("Two", "Three"))
    )
    subprocess.run(["weasyprint", "-q", html, doc / "source.pdf"], check=True)
    html.unlink()
    return doc


def states(result):
    return [tuple(line.split("\t")[:2]) for line in result.stdout.splitlines()]


def finish(doc, part, text, *options):
    return run("done", doc, "km", part, *options, stdin=text)
