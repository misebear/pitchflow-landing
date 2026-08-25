from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BANNED = ("완벽하게 분석", "병원에서나 쓰이던", "성대 건강 상태", '"aggregateRating"')


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title_count = 0
        self.description_count = 0
        self.canonical_count = 0
        self.json_ld: list[str] = []
        self._in_title = False
        self._in_json_ld = False
        self._buffer: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "title":
            self.title_count += 1
            self._in_title = True
        if tag == "meta" and values.get("name") == "description":
            self.description_count += 1
        if tag == "link" and values.get("rel") == "canonical":
            self.canonical_count += 1
        if tag == "script" and values.get("type") == "application/ld+json":
            self._in_json_ld = True
            self._buffer = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_json_ld:
            self._in_json_ld = False
            self.json_ld.append("".join(self._buffer))

    def handle_data(self, data: str) -> None:
        if self._in_json_ld:
            self._buffer.append(data)


def verify_page(path: Path) -> list[str]:
    problems: list[str] = []
    text = path.read_text(encoding="utf-8")
    parser = PageParser()
    parser.feed(text)
    if parser.title_count != 1:
        problems.append(f"{path}: expected one title")
    if parser.description_count != 1:
        problems.append(f"{path}: expected one meta description")
    if parser.canonical_count != 1:
        problems.append(f"{path}: expected one canonical")
    if not parser.json_ld:
        problems.append(f"{path}: missing JSON-LD")
    for value in parser.json_ld:
        try:
            json.loads(value)
        except json.JSONDecodeError as error:
            problems.append(f"{path}: invalid JSON-LD: {error}")
    for phrase in BANNED:
        if phrase in text:
            problems.append(f"{path}: banned claim {phrase!r}")
    if "play.google.com/store/apps/details?id=com.pitchflow.vocal" not in text:
        problems.append(f"{path}: missing Play URL")
    return problems


def main() -> None:
    pages = [ROOT / "index.html", *sorted(path for path in ROOT.glob("**/index.html") if path.parent != ROOT)]
    problems = [problem for page in pages for problem in verify_page(page)]
    sitemap = ET.parse(ROOT / "sitemap.xml")
    urls = sitemap.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url")
    if len(urls) != len(pages):
        problems.append(f"sitemap URL count {len(urls)} does not match page count {len(pages)}")
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if "Sitemap: https://misebear.github.io/pitchflow-landing/sitemap.xml" not in robots:
        problems.append("robots.txt missing canonical sitemap")
    if problems:
        raise SystemExit("\n".join(problems))
    print(json.dumps({"ok": True, "pages": len(pages), "sitemapUrls": len(urls)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
