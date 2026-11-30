#!/usr/bin/env python3
"""Check the required documentation files and relative Markdown links."""

import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / ".github/project-standards.json"
LINK = re.compile(r"]\(([^\s)]+)\)")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)


def headings(path: Path) -> set[str]:
    anchors = set()
    for title in HEADING.findall(path.read_text(encoding="utf-8")):
        slug = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
        anchor = slug
        suffix = 1
        while anchor in anchors:
            anchor = f"{slug}-{suffix}"
            suffix += 1
        anchors.add(anchor)
    return anchors


def link_errors(source: Path) -> list[str]:
    errors = []
    markdown = source.read_text(encoding="utf-8")
    for destination in LINK.findall(markdown):
        url = urlsplit(destination)
        if url.scheme or url.netloc:
            continue
        target = (source.parent / unquote(url.path)).resolve() if url.path else source
        if not target.is_relative_to(ROOT) or not target.exists():
            errors.append(f"{source.relative_to(ROOT)}: invalid target {destination}")
        elif url.fragment and target.suffix.lower() == ".md":
            if unquote(url.fragment) not in headings(target):
                errors.append(f"{source.relative_to(ROOT)}: missing heading {destination}")
    return errors


def main() -> int:
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    errors = []
    for name in contract["required_paths"]:
        path = ROOT / name
        if not path.is_file() or not path.read_bytes().strip():
            errors.append(f"{name}: required non-empty file missing")
    for name in contract["managed_link_files"]:
        path = ROOT / name
        if path.is_file():
            errors.extend(link_errors(path))
    if errors:
        print("\n".join(errors))
        return 1
    print("Required project files, relative links and Markdown anchors verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
