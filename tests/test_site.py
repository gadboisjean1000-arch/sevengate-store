"""Contrats de la page statique Supela : marque, liens, et absence de sur-promesse."""

from __future__ import annotations

import socketserver
import threading
import urllib.request
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = (ROOT / "index.html").read_text(encoding="utf-8")
PAGE = INDEX.casefold()

PROJECTS = (
    "https://github.com/gadboisjean1000-arch/omega-zero-4d",
    "https://github.com/gadboisjean1000-arch/Supela-K3-Omega",
    "https://github.com/gadboisjean1000-arch/supela-aims-audit",
)

FORBIDDEN = (
    "sevengate.store",
    "omegahub",
    "squarespace",
    "vercel",
    "railway",
    "certifié",
    "certifie",
    "31/31",
    "13/13",
    "100%",
    "101%",
    "souverain",
    "production ready",
    "gratuit",
)


class _Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.langs: list[str] = []
        self.title: list[str] = []
        self.text: list[str] = []
        self._skip = 0
        self._in_title = False
        self.hrefs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag in {"style", "script"}:
            self._skip += 1
        if tag == "html" and values.get("lang"):
            self.langs.append(values["lang"])
        if tag == "title":
            self._in_title = True
        if tag == "a" and values.get("href"):
            self.hrefs.append(values["href"] or "")

    def handle_endtag(self, tag: str) -> None:
        if tag in {"style", "script"} and self._skip:
            self._skip -= 1
        if tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title.append(data)
        elif not self._skip:
            self.text.append(data)


def _parsed() -> _Collector:
    parser = _Collector()
    parser.feed(INDEX)
    return parser


def test_document_is_french_and_named_supela() -> None:
    parsed = _parsed()
    assert parsed.langs == ["fr"]
    assert "Supela" in "".join(parsed.title)
    assert "<script" not in PAGE


def test_three_project_links_are_present() -> None:
    hrefs = _parsed().hrefs
    for url in PROJECTS:
        assert url in hrefs


def test_aims_disclaimer_is_visible() -> None:
    assert "Ce n'est pas une certification." in INDEX
    assert "Ce n'est pas une déclaration de conformité." in INDEX
    assert "aligné sur le texte de l'ISO/IEC 42001:2023" in INDEX
    assert "Brouillon, non ratifié" in INDEX


def test_page_does_not_overclaim() -> None:
    visible = " ".join(_parsed().text).casefold()
    for phrase in FORBIDDEN:
        assert phrase not in visible, phrase
    assert "sevengate" not in visible.replace("sevengate-store", "")


def test_author_and_license_are_attributed() -> None:
    assert "Jean-François Gadbois" in INDEX
    assert "https://orcid.org/0009-0001-5361-6795" in INDEX
    assert "Apache-2.0" in INDEX
    assert "#![forbid(unsafe_code)]" in INDEX


def test_removed_deploy_files_stay_absent() -> None:
    absent = (
        "CNAME",
        "vercel.json",
        "railway.json",
        "Procfile",
        "api_cloud.py",
        "api_server_simple.py",
        "requirements.txt",
        "DNS_SETUP.md",
        "DEPLOYMENT_GUIDE.md",
    )
    for name in absent:
        assert not (ROOT / name).exists(), name
    assert (ROOT / ".nojekyll").is_file()
    assert (ROOT / "index.html").is_file()


def test_deployment_doc_explains_cname_removal() -> None:
    doc = (ROOT / "DEPLOIEMENT.md").read_text(encoding="utf-8").casefold()
    assert "cname" in doc
    assert "sevengate.store" in doc
    assert "squarespace" in doc
    assert "github.io/sevengate-store" in doc
    assert "custom domain" in doc
    assert "ne sont pas utilisés" in doc
    for removed in ("vercel.json", "railway.json", "procfile"):
        assert removed in doc
    assert "docker-compose" not in doc


def test_static_server_returns_the_page() -> None:
    handler = lambda *args, **kwargs: SimpleHTTPRequestHandler(  # noqa: E731
        *args, directory=str(ROOT), **kwargs
    )
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5) as response:
            body = response.read().decode("utf-8")
            assert response.status == 200
            assert "text/html" in response.headers.get("Content-Type", "")
            assert "Supela" in body
            for url in PROJECTS:
                assert url in body
    finally:
        httpd.shutdown()
        httpd.server_close()
