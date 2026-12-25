# translate-docs

Free Khmer translations of public documents, made with [Claude Code](https://claude.com/claude-code) and checked by people.

> **Status:** in development. The `/translate` command is not ready yet. Follow [issue #1](https://github.com/HORKimhab/translate-docs/issues/1) for progress.

## Planned usage

Run inside Claude Code from the root of this repo:

```text
/translate km path/to/file.pdf
/translate km path/to/file.pdf 1-10
```

The first command translates a whole file into Khmer; the second translates only PDF pages 1-10. The first version will accept Markdown, text, and PDF files. Web pages, folders, Word files, and English output come later.

## Where to find translations

Each document will have its own folder, `docs/<topic>/<document>/`:

| File | Content |
|---|---|
| `km.md` | Khmer translation |
| `meta.yml` | Source link, publisher, license, and review status |

PDF versions will be on the [Releases](https://github.com/HORKimhab/translate-docs/releases) page.

A `draft` translation has not been checked yet. A `reviewed` one has been checked by a fluent Khmer reader.

## Which documents are allowed

Only documents that may be translated and shared: public domain, an open license that allows translations, or written permission from the owner. Being free to read online is not enough.

## Help out

[Open an issue](https://github.com/HORKimhab/translate-docs/issues/new) to suggest a document or report a translation mistake. For a new document, include its link and license.

## Disclaimer

These translations are unofficial. If a translation and the original differ, follow the original. Each document keeps its own license.
