import json
import os
import subprocess
import sys
import threading
from email import message_from_bytes
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from conftest import META, SCRIPT, SOURCE, finish

TOKEN = "123456:fake-token_ABC"
PDF = b"%PDF-1.7 translated"


class FakeTelegram:
    def __init__(self):
        self.chat = {"id": -42, "type": "group", "title": "Reviewers"}
        self.failure = None
        self.sent = []
        self.calls = []
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                body = self.rfile.read(int(self.headers["Content-Length"]))
                method = self.path.rpartition("/")[2]
                fake.calls.append(self.path)
                status, reply = 200, {"ok": True, "result": fake.chat}
                if fake.failure:
                    status, reply = 400, {"ok": False, "description": fake.failure}
                elif method == "sendDocument":
                    head = f"Content-Type: {self.headers['Content-Type']}\r\n\r\n"
                    fake.sent.append(
                        {
                            part.get_param("name", header="content-disposition"): (
                                part.get_filename(),
                                part.get_payload(decode=True),
                            )
                            for part in message_from_bytes(head.encode() + body).get_payload()
                        }
                    )
                data = json.dumps(reply).encode()
                self.send_response(status)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *args):
                pass

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, args=(0.01,), daemon=True).start()


@pytest.fixture
def telegram():
    fake = FakeTelegram()
    yield fake
    fake.server.shutdown()
    fake.server.server_close()


@pytest.fixture
def private_doc(tmp_path):
    folder = tmp_path / "private" / "health" / "health-guide"
    folder.mkdir(parents=True)
    (folder / "source.md").write_text(SOURCE)
    (folder / "meta.yml").write_text(META)
    assert finish(folder, "guide", "# មគ្គុទ្ទេសក៍").returncode == 0
    (folder / "km.pdf").write_bytes(PDF)
    (tmp_path / ".env").write_text(f"TELEGRAM_BOT_TOKEN={TOKEN}\nTELEGRAM_CHAT_ID=-42\n")
    return folder


@pytest.fixture
def upload(tmp_path, telegram):
    def call(folder, lang="km", answer="yes\n", **settings):
        env = {key: value for key, value in os.environ.items() if "TELEGRAM" not in key}
        return subprocess.run(
            [sys.executable, str(SCRIPT), "telegram", str(folder), lang],
            input=answer,
            capture_output=True,
            text=True,
            cwd=tmp_path,
            env={**env, "TELEGRAM_API_URL": telegram.url, **settings},
        )

    return call


def test_only_the_translated_pdf_is_sent(private_doc, telegram, upload):
    result = upload(private_doc)
    assert result.returncode == 0, result.stderr
    [message] = telegram.sent
    assert message["document"] == ("health-guide-km.pdf", PDF)
    assert message["chat_id"][1] == b"-42"
    assert set(message) == {"chat_id", "caption", "document"}
    caption = message["caption"][1].decode()
    assert "Health Guide" in caption
    assert "draft, 1 of 3 parts" in caption
    assert "Unofficial translation" in caption


def test_nothing_is_sent_without_a_yes(private_doc, telegram, upload):
    for answer in ("no\n", "\n", ""):
        result = upload(private_doc, answer=answer)
        assert result.returncode == 1
        assert "not sent" in result.stderr
    assert telegram.sent == []


def test_file_size_and_chat_are_shown_before_sending(private_doc, telegram, upload):
    (private_doc / "km.pdf").write_bytes(b"x" * 2048)
    shown = upload(private_doc, answer="no\n").stdout
    assert "health-guide-km.pdf" in shown
    assert "2 KB" in shown
    assert "Reviewers" in shown
    assert "group" in shown


@pytest.mark.parametrize("lang", ["source", "meta", "../health-guide/km", "glossary"])
def test_other_files_are_refused(private_doc, telegram, upload, lang):
    (private_doc / "source.pdf").write_bytes(b"%PDF original")
    result = upload(private_doc, lang)
    assert result.returncode == 1
    assert result.stderr.startswith("FAIL")
    assert telegram.calls == []


def test_link_to_the_original_is_refused(private_doc, telegram, upload):
    (private_doc / "original.pdf").write_bytes(b"%PDF original")
    (private_doc / "km.pdf").unlink()
    (private_doc / "km.pdf").symlink_to(private_doc / "original.pdf")
    result = upload(private_doc)
    assert result.returncode == 1
    assert result.stderr.startswith("FAIL")
    assert telegram.calls == []


def test_folder_outside_private_is_refused(private_doc, telegram, upload, tmp_path):
    public = tmp_path / "docs" / "health-guide"
    public.parent.mkdir()
    private_doc.rename(public)
    for folder in (public, tmp_path / "private" / ".." / "docs" / "health-guide"):
        result = upload(folder)
        assert result.returncode == 1
        assert "private" in result.stderr
    assert telegram.calls == []


def test_missing_pdf_stops(private_doc, telegram, upload):
    (private_doc / "km.pdf").unlink()
    result = upload(private_doc)
    assert result.returncode == 1
    assert "docs.py pdf" in result.stderr
    assert telegram.calls == []


def test_pdf_older_than_the_translation_stops(private_doc, telegram, upload):
    edited = (private_doc / "km.md").stat().st_mtime
    os.utime(private_doc / "km.pdf", (edited - 60, edited - 60))
    result = upload(private_doc)
    assert result.returncode == 1
    assert "docs.py pdf" in result.stderr
    assert telegram.calls == []


@pytest.mark.parametrize("kind", ["channel", "supergroup"])
def test_public_chat_is_refused(private_doc, telegram, upload, kind):
    telegram.chat = {"id": -42, "type": kind, "title": "News", "username": "news"}
    result = upload(private_doc)
    assert result.returncode == 1
    assert "public" in result.stderr
    assert telegram.sent == []


def test_person_with_a_username_is_accepted(private_doc, telegram, upload):
    telegram.chat = {"id": 42, "type": "private", "first_name": "Dara", "username": "dara"}
    result = upload(private_doc)
    assert result.returncode == 0, result.stderr
    assert "Dara" in result.stdout


@pytest.mark.parametrize("name", ["TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"])
def test_missing_setting_stops(private_doc, telegram, upload, name):
    result = upload(private_doc, **{name: ""})
    assert result.returncode == 1
    assert name in result.stderr
    assert telegram.calls == []


def test_token_is_never_shown(private_doc, telegram, upload):
    results = [upload(private_doc)]
    telegram.failure = f"chat not found for {TOKEN}"
    results.append(upload(private_doc))
    assert "chat not found" in results[-1].stderr
    results.append(upload(private_doc, TELEGRAM_API_URL="http://127.0.0.1:1"))
    results.append(upload(private_doc, TELEGRAM_BOT_TOKEN=f"{TOKEN} \x01"))
    for result in results:
        assert TOKEN not in result.stdout + result.stderr
    for result in results[1:]:
        assert result.returncode == 1
        assert result.stderr.startswith("FAIL")
