# translate-docs

Faithful Khmer translations of public documents, shared openly. This repo is **public**: everything committed here is published.

## Layout

- `.claude/skills/translate/`: the `/translate` skill. `languages/<lang>.md` holds a language's translation rules and `glossary/<lang>.md` its approved terms.
- `docs/<topic>/<doc-slug>/`: one folder per document.
  - `meta.yml`: source URL, publisher, license, access date, progress, and review status.
  - `source.<ext>`: the original, only when its license allows redistribution.
  - `images/<lang>/`: diagrams redrawn with translated labels.
  - `<lang>.md`: the translation, and the only place to edit its text. The PDF is built from it.
- `docs/README.md`: the document list, generated from every `meta.yml`. Never edit it by hand.

`private/<topic>/<doc-slug>/` holds documents that must not be published. Git ignores it: never commit it or name its documents in public. `docs.py telegram` sends only its `<lang>.pdf` to a private chat; run it only when asked.

Built PDFs (`<lang>.pdf`) are committed beside their translation and also shared through GitHub Releases. Rebuild them with `docs.py pdf` after every edit to `<lang>.md`.

## Allowed documents

Public domain, an open license that permits translations, or written permission from the owner. Free to read online is not enough: a no-derivatives license such as CC BY-ND does not permit sharing translations. When the license is missing or unclear, stop and ask.

## Licenses

- The skill, scripts, tests, templates, glossary, and project docs are MIT (`LICENSE`). MIT never covers `source.*` files, their images, or translations.
- A translation takes the same license as its original; for a public domain original it is CC0 1.0; for a choice of licenses it offers the same choice; with written permission, the terms of that permission apply.
- `license` in `meta.yml` records the original's license, plus the translation's when it differs, because the note shows this value: `Public domain (translation: CC0 1.0)`, `Written permission from <owner>: <terms>`.

## Translations

- Every translation is full and faithful, never a summary.
- Every translation gives the original wording in brackets beside each heading and the first use of each key term, by the rules in `languages/<lang>.md`.
- Every translation ends with a reference to the original: publisher, title, URL, and access date. `docs.py` adds it from `meta.yml`, in English under a translated heading. The document's own references and citation numbers are kept unchanged.
- PDF text is justified, with line breaks only between words. `docs.py pdf` does this; keep it when changing the template.
- Every translation carries the unofficial translation note, a link to the original, its license, and the translation date.
- A translation starts as `draft`. Only a fluent human reader's check makes it `reviewed`; Claude never sets that status on its own.
- A translation edited by hand is never overwritten without asking.
- The note at the top and the reference at the end of `<lang>.md` are regenerated; edit their wording in `languages/<lang>.md`. Keep the `<a id="...">` lines, which track progress.

## Verify

Run before every commit; both must pass:

```sh
uv run pytest
uv run .claude/skills/translate/scripts/docs.py index
```

## Publishing

Commit, push, open a PR, or create a Release only when asked.
