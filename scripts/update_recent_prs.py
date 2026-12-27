#!/usr/bin/env python3
"""Update the merged PR count and recent merged PR list in README.md."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"

COUNT_RE = re.compile(
    r"(<!-- MERGED_COUNT:START -->).*?(<!-- MERGED_COUNT:END -->)",
    re.DOTALL,
)
RECENT_RE = re.compile(
    r"(<!-- RECENT_PRS:START -->).*?(<!-- RECENT_PRS:END -->)",
    re.DOTALL,
)


def fetch_merged_prs(username: str, token: str | None, limit: int = 5) -> tuple[int, list[dict]]:
    query = f"is:pr is:merged author:{username} -user:{username}"
    params = urllib.parse.urlencode(
        {
            "q": query,
            "sort": "updated",
            "order": "desc",
            "per_page": 25,
        }
    )
    url = f"https://api.github.com/search/issues?{params}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{username}-profile-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    total_count = int(payload.get("total_count", 0))
    items = payload.get("items") or []
    items.sort(key=lambda item: item.get("closed_at") or item.get("updated_at") or "", reverse=True)
    return total_count, items[:limit]


def _clean_title(title: str, max_len: int = 92) -> str:
    collapsed = " ".join(title.split())
    escaped = collapsed.replace("<", "&lt;").replace(">", "&gt;")
    if len(escaped) > max_len:
        escaped = escaped[: max_len - 1].rstrip() + "…"
    return escaped


def _repo_from_item(item: dict) -> str:
    repo_url = item.get("repository_url") or ""
    marker = "/repos/"
    if marker in repo_url:
        return repo_url.split(marker, 1)[1]
    html_url = item.get("html_url") or ""
    parts = urllib.parse.urlparse(html_url).path.strip("/").split("/")
    if len(parts) >= 2:
        return f"{parts[0]}/{parts[1]}"
    return "unknown/repo"


def format_pr_lines(items: list[dict]) -> str:
    lines: list[str] = []
    for item in items:
        date = (item.get("closed_at") or item.get("updated_at") or "")[:10]
        repo = _repo_from_item(item)
        number = item.get("number")
        url = item.get("html_url") or ""
        title = _clean_title(item.get("title") or "")
        lines.append(f"- `{date}` — [**{repo}#{number}**]({url}): {title}")
    return "\n".join(lines)


def update_readme(readme_text: str, total_count: int, recent_block: str) -> str:
    if not COUNT_RE.search(readme_text) or not RECENT_RE.search(readme_text):
        raise ValueError("Required README markers (MERGED_COUNT / RECENT_PRS) not found.")

    updated = COUNT_RE.sub(lambda m: f"{m.group(1)}{total_count}{m.group(2)}", readme_text, count=1)
    updated = RECENT_RE.sub(lambda m: f"{m.group(1)}\n{recent_block}\n{m.group(2)}", updated, count=1)
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--username", default=os.environ.get("GITHUB_USERNAME", "TheCaptainUniverse"))
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    token = os.environ.get("GITHUB_TOKEN") or None
    total_count, items = fetch_merged_prs(args.username, token=token, limit=args.limit)
    if not items:
        print("No merged PRs returned; leaving README untouched.", file=sys.stderr)
        return 0

    recent_block = format_pr_lines(items)
    original = README_PATH.read_text(encoding="utf-8")
    updated = update_readme(original, total_count, recent_block)

    if args.dry_run:
        print(f"Total merged upstream PRs: {total_count}")
        print(recent_block)
        return 0

    if updated == original:
        print("README.md is already up to date.")
        return 0

    README_PATH.write_text(updated, encoding="utf-8")
    print(f"Updated README.md ({total_count} merged upstream PRs).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
