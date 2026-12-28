# translate-docs

Free Khmer translations of public documents, made with [Claude Code](https://claude.com/claude-code) and checked by people.

> **Status:** early version. The Bitcoin paper, the PQB paper, and the Ethereum whitepaper are drafts that no fluent reader has checked yet. Follow [issue #2](https://github.com/HORKimhab/translate-docs/issues/2), [issue #9](https://github.com/HORKimhab/translate-docs/issues/9), and [issue #14](https://github.com/HORKimhab/translate-docs/issues/14) for progress.

## Usage

Install the tools once (macOS), plus the [Bayon](https://fonts.google.com/specimen/Bayon) and [Battambang](https://fonts.google.com/specimen/Battambang) fonts:

```sh
brew install uv weasyprint poppler
```

Then run inside Claude Code from the root of this repo:

```text
/translate km path/to/file.pdf
/translate km path/to/file.pdf 1-10
```

The first command translates a whole file into Khmer; the second translates only PDF pages 1-10. Markdown, text, and PDF files work. Web pages, folders, Word files, and English output come later.

Run the same command again to resume: finished parts are skipped, and your own edits are kept.

## Where to find translations

See the [document list](docs/README.md). Each document has its own folder, `docs/<topic>/<document>/`:

| File | Content |
|---|---|
| `km.md` | Khmer translation |
| `meta.yml` | Source link, publisher, license, and review status |

PDF versions are beside each translation in `docs/`, and on the [Releases](https://github.com/HORKimhab/translate-docs/releases) page.

A `draft` translation has not been checked yet. A `reviewed` one has been checked by a fluent Khmer reader.

## Send a private translation to Telegram

Keep a document that must not be published in `private/<topic>/<document>/`, which git ignores. This command sends its translated PDF, and no other file, to one private Telegram chat, group, or channel:

```sh
uv run .claude/skills/translate/scripts/docs.py telegram private/<topic>/<document> km
```

Set it up once:

1. Create a bot with [@BotFather](https://t.me/BotFather) and add it to a private group, make it an admin of a private channel, or send it a message.
2. Find the chat's numeric ID in the bot's [`getUpdates`](https://core.telegram.org/bots/api#getupdates) reply.
3. Put both in `.env`, which git also ignores:

   ```sh
   TELEGRAM_BOT_TOKEN=<token>
   TELEGRAM_CHAT_ID=<number>
   ```

The command shows the file and the chat, and sends only after you type `yes`. The message text is only the original's file name, or its title when the source link has no file name. It refuses channels and groups that outsiders can find, and a PDF older than its translation. Everyone in the chat gets a copy, so check first that the document's license or permission allows that.

## Which documents are allowed

Only documents that may be translated and shared: public domain, an open license that allows translations, or written permission from the owner. Being free to read online is not enough.

## Help out

[Open an issue](https://github.com/HORKimhab/translate-docs/issues/new) to suggest a document or report a translation mistake. For a new document, include its link and license.

## Donate

<table>
  <tr>
    <td valign="top" width="65%">
      <p>Support this project with PayPal or by scanning the QR code.</p>
      <p>Your donation helps translate public documents into Khmer, have fluent readers check them, and share them with everyone for free.</p>
      <p>👦 សម្រាប់ការបរិច្ចាគរបស់អ្នក ១០% នឹងត្រូវបានចូលរួមចំណែកជូនមន្ទីរពេទ្យគន្ធបុប្ផា។</p>
      <p>👦 Ten percent of your donation will be contributed to Kantha Bopha Children's Hospital.</p>
    </td>
    <td align="center" valign="top" width="35%">
      <a href="https://www.paypal.com/donate/?hosted_button_id=GHBZLGLY76KNA"><img src="https://www.paypalobjects.com/en_US/i/btn/btn_donateCC_LG.gif" alt="Donate with PayPal"></a>
      <br><br>
      <a href="https://github.com/HORKimhab/awesome-cybersecurity-resources/blob/main/data/images/aba-merchant-hkimhab.jpeg"><img src="https://raw.githubusercontent.com/HORKimhab/awesome-cybersecurity-resources/refs/heads/main/data/images/aba-merchant-hkimhab.jpeg" alt="ABA QR code for donations" height="180"></a>
      <br>
      <sub>Scan with ABA Mobile · Click to enlarge</sub>
      <br>
      <sub><a href="https://github.com/HORKimhab/poc-cve-collection/tree/main/asset/donate-image">View donation records and images →</a></sub>
    </td>
  </tr>
</table>

## Disclaimer

These translations are unofficial. If a translation and the original differ, follow the original.

## License

| Content | License |
|---|---|
| Skill, scripts, tests, templates, glossary, and project docs | [MIT](LICENSE) |
| Original documents (`source.*`) and their images | The original's own license, unchanged |
| Translations (`km.md`, its diagrams, and its PDF) | The same license as the original |

The MIT license does not cover original documents or their translations. The note at the top of each translation shows the original's license, and the translation's own license or terms when they differ.

When the original is in the public domain, our translation is too, under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). When the original offers a choice of licenses, the translation offers the same choice. When we translate with written permission, the terms of that permission apply.
