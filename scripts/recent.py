#!/usr/bin/env python3
"""Writes my most recently pushed repos into README.md, between the recent:start/end markers.

Runs in GitHub Actions (see .github/workflows/snake.yml). Locally:
    GITHUB_TOKEN=... python3 scripts/recent.py
Test without network:
    python3 scripts/recent.py --from-file repos.json
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

USER = "Kirito-1345"
SKIP = {USER}          # the profile repo itself
LIMIT = 4
README = Path(__file__).resolve().parent.parent / "README.md"
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def fetch():
    req = urllib.request.Request(
        f"https://api.github.com/users/{USER}/repos?type=owner&sort=pushed&per_page=30",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"},
    )
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def render(repos):
    lines = []
    for r in repos:
        if r["name"] in SKIP or r.get("fork") or r.get("private"):
            continue
        d = datetime.strptime(r["pushed_at"][:10], "%Y-%m-%d")
        when = f"{d.day} {MONTHS[d.month - 1]} {d.year}"
        desc = (r.get("description") or "").strip().rstrip(".")
        tail = f": {desc}" if desc else ""
        lines.append(f"- **[{r['name']}]({r['html_url']})**{tail} <sub>pushed {when}</sub>")
        if len(lines) == LIMIT:
            break
    return "\n".join(lines)


def main():
    if "--from-file" in sys.argv:
        repos = json.loads(Path(sys.argv[sys.argv.index("--from-file") + 1]).read_text())
    else:
        repos = fetch()
    block = render(repos)
    text = README.read_text(encoding="utf-8")
    new = re.sub(r"(<!-- recent:start[^>]*-->\n).*?(<!-- recent:end -->)",
                 lambda m: m.group(1) + (block + "\n" if block else "") + m.group(2),
                 text, flags=re.S)
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README updated")
    else:
        print("README unchanged")


if __name__ == "__main__":
    main()
