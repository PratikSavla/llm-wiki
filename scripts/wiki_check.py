#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from pathlib import Path

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def find_broken_links(root: Path) -> list[tuple[Path, str]]:
    broken: list[tuple[Path, str]] = []
    for path in root.rglob("*.md"):
        try:
            content = path.read_text(encoding="utf-8")
        except Exception:
            continue
        for _, target in LINK_RE.findall(content):
            if target.startswith("http://") or target.startswith("https://") or target.startswith("#"):
                continue
            target_path = (path.parent / target).resolve()
            if not target_path.exists():
                broken.append((path, target))
    return broken


def find_orphans(root: Path, index_file: Path) -> list[Path]:
    indexed = set()
    if index_file.exists():
        try:
            content = index_file.read_text(encoding="utf-8")
            indexed = {m[1] for m in LINK_RE.findall(content)}
        except Exception:
            indexed = set()
    pages = [p for p in root.rglob("*.md") if p.name not in {"index.md", "log.md"}]
    orphans = []
    for page in pages:
        rel = page.relative_to(root).as_posix()
        if rel not in indexed:
            orphans.append(page)
    return orphans


def main() -> None:
    parser = argparse.ArgumentParser(description="Basic wiki health checks")
    parser.add_argument("--root", default="wiki", help="wiki root")
    args = parser.parse_args()

    root = Path(args.root)
    broken = find_broken_links(root)
    orphans = find_orphans(root, root / "index.md")

    print("# Wiki check")
    print(f"broken_links={len(broken)}")
    for path, target in broken[:50]:
        print(f"BROKEN {path}: {target}")

    print(f"orphans={len(orphans)}")
    for path in orphans[:50]:
        print(f"ORPHAN {path}")


if __name__ == "__main__":
    main()
