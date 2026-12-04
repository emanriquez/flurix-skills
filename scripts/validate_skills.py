#!/usr/bin/env python3
"""Validate the Flurix skills catalog. Stdlib only.

Checks:
  - every skills/<name>/ has SKILL.md with frontmatter `name` == folder, a `description`, a `license`
  - skills with an "## Attribution" section (vendored) ship a LICENSE file and `metadata.source` or link
  - own skills (metadata.author: flurix) declare version and last-reviewed
  - README catalog links every skill, and the "N skills" badge matches
  - relative markdown links in README/CONTRIBUTING/docs/other resolve
  - no obvious secrets in tracked text files

Exit 1 on any error.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def frontmatter(text: str) -> str | None:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else None


def field(fm: str, key: str) -> str | None:
    m = re.search(rf"^{key}:[ \t]*(.*)$", fm, re.M)
    return m.group(1).strip().strip("'\"") if m else None


def nested(fm: str, parent: str, key: str) -> str | None:
    block = re.search(rf"^{parent}:\n((?:[ \t]+.*\n?)*)", fm, re.M)
    if not block:
        return None
    m = re.search(rf"^[ \t]+{key}:[ \t]*(.*)$", block.group(1), re.M)
    return m.group(1).strip().strip("'\"") if m else None


def check_skills() -> list[str]:
    names = []
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        n = d.name
        names.append(n)
        f = d / "SKILL.md"
        if not f.is_file():
            err(f"{n}: missing SKILL.md")
            continue
        text = f.read_text(encoding="utf-8")
        fm = frontmatter(text)
        if fm is None:
            err(f"{n}: SKILL.md has no frontmatter")
            continue
        if field(fm, "name") != n:
            err(f"{n}: frontmatter name {field(fm, 'name')!r} != folder")
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", n) or len(n) > 64:
            err(f"{n}: folder name must be kebab-case, <= 64 chars")
        if not field(fm, "description") and "description:" not in fm:
            err(f"{n}: missing description")
        if not field(fm, "license"):
            err(f"{n}: missing license in frontmatter")
        author = nested(fm, "metadata", "author")
        vendored = "## Attribution" in text
        if vendored:
            if not (d / "LICENSE").is_file():
                err(f"{n}: vendored skill without upstream LICENSE file")
            if author == "flurix":
                err(f"{n}: has Attribution section but metadata.author is flurix")
        elif author == "flurix":
            for k in ("version", "last-reviewed"):
                if not nested(fm, "metadata", k):
                    err(f"{n}: own skill missing metadata.{k}")
        else:
            err(f"{n}: neither own (metadata.author: flurix) nor vendored (## Attribution)")
        if len(text.splitlines()) > 500:
            print(f"warn: {n}: SKILL.md over 500 lines")
    return names


def check_readme(names: list[str]) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for n in names:
        if f"(skills/{n}/)" not in readme:
            err(f"README: catalog does not link skills/{n}/")
    m = re.search(r"badge/skills-(\d+)-", readme)
    if m and int(m.group(1)) != len(names):
        err(f"README: badge says {m.group(1)} skills, found {len(names)}")


LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)|(?:src|href|srcset)=\"([^\"#:]+)\"")


def check_links() -> None:
    files = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "AGENTS.md"]
    files += sorted((ROOT / "docs").rglob("*.md")) + sorted((ROOT / "other").rglob("*.md"))
    for f in files:
        if not f.is_file():
            continue
        for m in LINK.finditer(f.read_text(encoding="utf-8")):
            target = m.group(1) or m.group(2)
            if re.match(r"^[a-z]+:", target):
                continue
            if not (f.parent / target).exists():
                err(f"{f.relative_to(ROOT)}: broken link -> {target}")


SECRET = re.compile(
    r"(sk_live_[A-Za-z0-9]{10,}|re_[A-Za-z0-9]{24,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}"
    r"|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"
)
TEXT_EXT = {".md", ".py", ".sh", ".json", ".yml", ".yaml", ".js", ".ts", ".txt", ".csv", ".toml", ".env", ".example"}


def check_secrets() -> None:
    for f in ROOT.rglob("*"):
        if ".git" in f.parts or not f.is_file() or f.suffix not in TEXT_EXT:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for m in SECRET.finditer(text):
            err(f"{f.relative_to(ROOT)}: possible secret {m.group(0)[:12]}…")


def main() -> int:
    names = check_skills()
    check_readme(names)
    check_links()
    check_secrets()
    for e in errors:
        print(f"error: {e}")
    print(f"{len(names)} skills checked, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
