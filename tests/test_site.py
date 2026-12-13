"""Contrats de la page statique Supela : marque, liens, et absence de sur-promesse."""

from __future__ import annotations

import hashlib
import socketserver
import subprocess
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
        self.imgs: list[dict[str, str | None]] = []
        self.metas: list[dict[str, str | None]] = []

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
        if tag == "img":
            self.imgs.append(values)
        if tag == "meta":
            self.metas.append(values)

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
    assert any(
        item.get("name") == "description" and (item.get("content") or "").strip()
        for item in parsed.metas
    )
    assert "<script" not in PAGE
    for token in (" onclick=", " onerror=", " onload=", " javascript:"):
        assert token not in PAGE
    for href in parsed.hrefs:
        assert not href.casefold().startswith("javascript:")
    for image in parsed.imgs:
        assert image.get("alt") is not None


def test_three_project_links_are_present() -> None:
    hrefs = _parsed().hrefs
    for url in PROJECTS:
        assert url in hrefs


def test_aims_disclaimer_is_visible() -> None:
    visible = " ".join(_parsed().text)
    assert "Ce n'est pas une certification." in visible
    assert "Ce n'est pas une déclaration de conformité." in visible
    assert "aligné sur le texte de l'ISO/IEC 42001:2023" in visible
    assert "Brouillon, non ratifié" in visible
    assert "Mentions et confidentialité" in visible


def test_page_does_not_overclaim() -> None:
    parsed = _parsed()
    visible = " ".join(parsed.text + parsed.title).casefold()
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
    assert not (ROOT / ".nojekyll").exists()
    assert (ROOT / "quarantine" / ".nojekyll").is_file()
    config = (ROOT / "_config.yml").read_text(encoding="utf-8")
    assert "exclude:" in config
    assert "quarantine" in config
    assert (ROOT / "index.html").is_file()
    assert (ROOT / "404.html").is_file()
    assert (ROOT / "robots.txt").is_file()
    assert (ROOT / "sitemap.xml").is_file()
    assert not (ROOT / "www").exists()


QUARANTINE_SHA256 = {
    "CLOUDFLARE": "a9b302fad8bf4cbae0a6800755b7bda5ce4ef5d7cf080730e99e3ccd58a4770e",
    "CNAME": "2d95142e64af3422e593524b17a06328d2d359e04800dd5fb9b0df109f2a66ee",
    "DEPLOYMENT_GUIDE.md": "bd05ad8c23eb0f2d44aa1db02a6d805a6baf7ed48deb732219413727d1133039",
    "DNS_SETUP.md": "401954e13c657500a49f5d1d56a689beb44766abd95b4fece64d62fb7f73938b",
    "Procfile": "8de568e6a60edc53c1fa6fffd2dad2fd425620d9bfa86bca5c178b3cc27ac117",
    "START.bat": "0ba47dac2b7b71019293eb068d29c00c57cb994b065d228824f99ac10deb3640",
    "TUNNEL.bat": "5a2ab06c6f337c93375b9355ed759bee1c92616a6f391dc32348b3a612cc314d",
    "api/finance.py": "e6a59dff88ae9c4b6c2ff23e2a7d689bc5401f964f3e3250c4bc8ed24d4340ef",
    "api/status.json": "b96eef7118d5ad62bcf1114f3b5712a9bd72fc0531e1b83d79646fe9dfc73461",
    "api_cloud.py": "58866402fd27473f4034e642b9cc39d8e8d3d9fde32661c40f02f2b43b3cacae",
    "api_server_simple.py": "3ab1a1842932d4c1c1fa5d140407bb255998c997408116cee1125226e34e381f",
    "railway.json": "58ab2da4e74c83edd39a66ce915d92ed53368b118eb2a59f2208ecef9d29eb5b",
    "requirements.txt": "225a169b94eab0ad401d8facc4d3108c77c68212436ff581fe958285a767ba13",
    "requirements_cloud.txt": "be3345c0562804d5cdeb8b75384cb32154c32e88bbb6c8e0a620a181c0be298a",
    "vercel.json": "1a129dda7edcd8a4427e3416f0c36ff033ad6aa7651d2d98839b3bad67a25399",
    ".nojekyll": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
}


def test_quarantine_keeps_exact_historical_bytes() -> None:
    folder = ROOT / "quarantine"
    for name, digest in QUARANTINE_SHA256.items():
        payload = (folder / name).read_bytes()
        assert hashlib.sha256(payload).hexdigest() == digest
    readme = (folder / "README.md").read_text(encoding="utf-8").casefold()
    assert "obsolète" in readme
    assert "pages" in readme
    assert "www/" in readme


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


def test_pages_output_excludes_quarantine() -> None:
    site = ROOT / "_site"
    if not site.is_dir():
        subprocess.run(
            [
                "jekyll",
                "build",
                "--source",
                str(ROOT),
                "--destination",
                str(site),
                "--quiet",
            ],
            check=True,
            cwd=ROOT,
        )
    assert site.is_dir()
    for path in site.rglob("*"):
        assert "quarantine" not in path.relative_to(site).parts
    for name in ("index.html", "404.html", "robots.txt", "sitemap.xml"):
        assert (site / name).read_bytes() == (ROOT / name).read_bytes()


def test_security_policy_states_duties_without_certification() -> None:
    policy = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
    assert "ne doit pas" in policy
    assert "Aucune certification." in policy
    assert "en convergence vers" in policy
    assert "ne doit pas être présenté comme certifié" in policy
    assert "security/advisories/new" in policy
    assert "quarantine/" in policy
    assert "conforme à" not in policy.casefold()


def test_license_reserves_all_rights_and_grants_none() -> None:
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "Copyright (c) 2026 Jean Gadbois. Tous droits réservés." in text
    assert "All rights reserved." in text
    assert "Aucune licence n'est concédée." in text
    assert "No license is granted." in text
    assert "Permission is hereby granted" not in text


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
