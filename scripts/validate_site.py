#!/usr/bin/env python3
"""Check local HTML links, assets and basic page accessibility requirements."""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = sorted(ROOT.glob("*.html"))
CSS_URL = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.duplicates: set[str] = set()
        self.references: list[tuple[str, str, dict[str, str]]] = []
        self.title_count = 0
        self.h1_count = 0
        self.description_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key: value or "" for key, value in attrs}
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)
        if tag == "a" and "href" in values:
            self.references.append((tag, values["href"], values))
        if tag in {"img", "script", "iframe", "source"} and "src" in values:
            self.references.append((tag, values["src"], values))
        if tag == "link" and "href" in values:
            self.references.append((tag, values["href"], values))
        if tag == "title":
            self.title_count += 1
        if tag == "h1":
            self.h1_count += 1
        if tag == "meta" and values.get("name", "").lower() == "description" and values.get("content", "").strip():
            self.description_count += 1


def parse_file(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    return parser


def main() -> int:
    errors: list[str] = []
    if not HTML_FILES:
        print("ERROR: no root-level HTML pages found.")
        return 1

    parsed_pages = {path: parse_file(path) for path in HTML_FILES}
    for path, parser in parsed_pages.items():
        label = path.relative_to(ROOT).as_posix()
        if parser.title_count != 1:
            errors.append(f"{label}: expected exactly one <title>, found {parser.title_count}")
        if parser.h1_count != 1:
            errors.append(f"{label}: expected exactly one <h1>, found {parser.h1_count}")
        if parser.description_count != 1:
            errors.append(f"{label}: expected exactly one non-empty meta description, found {parser.description_count}")
        for duplicate in sorted(parser.duplicates):
            errors.append(f"{label}: duplicate id {duplicate!r}")

        for tag, raw_url, attrs in parser.references:
            if tag == "img" and "alt" not in attrs:
                errors.append(f"{label}: image is missing alt text ({raw_url!r})")
            if attrs.get("target", "").lower() == "_blank":
                rel = set(attrs.get("rel", "").lower().split())
                if not {"noopener", "noreferrer"}.issubset(rel):
                    errors.append(f"{label}: target=_blank link must include rel=noopener noreferrer")

            url = urlsplit(raw_url)
            if url.scheme or url.netloc:
                continue
            if raw_url.startswith("/"):
                errors.append(f"{label}: use a relative internal URL, not {raw_url!r}")
                continue
            if not url.path and not url.fragment:
                continue

            target = (path.parent / unquote(url.path)).resolve() if url.path else path.resolve()
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(f"{label}: reference escapes the site root ({raw_url!r})")
                continue
            if not target.is_file():
                errors.append(f"{label}: missing local target {raw_url!r}")
                continue
            if url.fragment and target.suffix.lower() == ".html":
                target_parser = parsed_pages.get(target)
                if target_parser is None:
                    target_parser = parse_file(target)
                    parsed_pages[target] = target_parser
                if unquote(url.fragment) not in target_parser.ids:
                    errors.append(f"{label}: missing fragment #{url.fragment} in {target.relative_to(ROOT).as_posix()}")

    for stylesheet in ROOT.glob("assets/*.css"):
        source = stylesheet.read_text(encoding="utf-8")
        for match in CSS_URL.finditer(source):
            raw_url = match.group(2).strip()
            url = urlsplit(raw_url)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (stylesheet.parent / unquote(url.path)).resolve()
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(f"{stylesheet.relative_to(ROOT).as_posix()}: asset escapes the site root ({raw_url!r})")
                continue
            if not target.is_file():
                errors.append(f"{stylesheet.relative_to(ROOT).as_posix()}: missing CSS asset {raw_url!r}")

    if errors:
        print("Site validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Site validation passed: {len(HTML_FILES)} HTML pages and local references checked.")
    print("External URLs are intentionally not fetched by this offline validator.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
