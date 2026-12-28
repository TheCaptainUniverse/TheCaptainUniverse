#!/usr/bin/env python3
"""Update merged PR stats, recent list, and animated SVG impact boards."""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
ASSETS_DIR = ROOT / "assets"

COUNT_RE = re.compile(
    r"(<!-- MERGED_COUNT:START -->).*?(<!-- MERGED_COUNT:END -->)",
    re.DOTALL,
)
RECENT_RE = re.compile(
    r"(<!-- RECENT_PRS:START -->).*?(<!-- RECENT_PRS:END -->)",
    re.DOTALL,
)

DOMAINS = (
    ("RAG & Memory", "blue"),
    ("LLM & Agents", "purple"),
    ("IR & Search", "green"),
    ("RecSys & Eval", "amber"),
)

# Explicit domain overrides for repositories already contributed to;
# any newly merged repo falls back to keyword classification below.
REPO_DOMAIN_OVERRIDES: dict[str, str] = {
    "neuml/txtai": "IR & Search",
    "terrier-org/pyterrier": "IR & Search",
    "chunkhound/chunkhound": "IR & Search",
    "StanislavV01/pdfctx": "IR & Search",
    "Jatin-Roopchandani/LORE": "IR & Search",
    "benmaster82/Kwipu": "IR & Search",
    "MotleyAI/slayer": "IR & Search",
    "trustgraph-ai/trustgraph": "RAG & Memory",
    "RUC-NLPIR/FlashRAG": "RAG & Memory",
    "doobidoo/mcp-memory-service": "RAG & Memory",
    "camelot-dev/camelot": "RAG & Memory",
    "EverMind-AI/SkillCorpus": "RAG & Memory",
    "TeleAI-UAGI/telemem": "RAG & Memory",
    "schmitech/orbit": "RAG & Memory",
    "linagora/openrag": "RAG & Memory",
    "stevereiner/flexible-graphrag": "RAG & Memory",
    "jztan/pdf-mcp": "RAG & Memory",
    "wzxsdf/DeepRAG": "RAG & Memory",
    "gptme/gptme": "LLM & Agents",
    "joeynyc/hermes-hudui": "LLM & Agents",
    "DemonDamon/AgenticX": "LLM & Agents",
    "NPC-Worldwide/npcpy": "LLM & Agents",
    "sirkirby/unifi-mcp": "LLM & Agents",
    "ZHangZHengEric/Sage": "LLM & Agents",
    "SearchSavior/OpenArc": "LLM & Agents",
    "yagobski/agentleak": "LLM & Agents",
    "datawhalechina/self-harness": "LLM & Agents",
    "attenlabs/hotato": "LLM & Agents",
    "whiteguo233/OpenBiliClaw": "RecSys & Eval",
    "DataScienceUIBK/Rankify": "RecSys & Eval",
    "OpenBMB/UltraEval-Audio": "RecSys & Eval",
    "phonism/genrec": "RecSys & Eval",
    "sb-ai-lab/RePlay": "RecSys & Eval",
}

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": "#131922",
        "panel": "#161e29",
        "pill_bg": "#1b2432",
        "pill_border": "#2d3748",
        "border": "#30363d",
        "divider": "#21262d",
        "text_primary": "#f0f6fc",
        "text_eyebrow": "#c9d1d9",
        "text_secondary": "#b1bac4",
        "text_muted": "#9ca3af",
        "dot_grid": "#6e7681",
        "green": "#3fb950",
        "blue": "#58a6ff",
        "purple": "#a371f7",
        "amber": "#d29922",
    },
    "light": {
        "bg": "#f8fafc",
        "panel": "#ffffff",
        "pill_bg": "#ffffff",
        "pill_border": "#d0d7de",
        "border": "#d0d7de",
        "divider": "#dce2e8",
        "text_primary": "#1f2328",
        "text_eyebrow": "#24292f",
        "text_secondary": "#32383f",
        "text_muted": "#424a53",
        "dot_grid": "#8c959f",
        "green": "#1a7f37",
        "blue": "#0969da",
        "purple": "#8250df",
        "amber": "#9a6700",
    },
}


def _github_get(url: str, username: str, token: str | None) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{username}-profile-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_all_merged_prs(username: str, token: str | None) -> tuple[int, list[dict]]:
    query = f"is:pr is:merged author:{username} -user:{username}"
    all_items: list[dict] = []
    total_count = 0

    for page in range(1, 6):
        params = urllib.parse.urlencode(
            {
                "q": query,
                "sort": "updated",
                "order": "desc",
                "per_page": 100,
                "page": page,
            }
        )
        url = f"https://api.github.com/search/issues?{params}"
        payload = _github_get(url, username=username, token=token)
        total_count = int(payload.get("total_count", 0))
        items = payload.get("items") or []
        all_items.extend(items)
        if len(items) < 100 or len(all_items) >= total_count:
            break

    all_items.sort(
        key=lambda item: item.get("closed_at") or item.get("updated_at") or "",
        reverse=True,
    )
    return total_count, all_items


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


def fetch_repo_metadata(
    repos: list[str], username: str, token: str | None
) -> dict[str, dict]:
    meta: dict[str, dict] = {}
    for repo in repos:
        try:
            data = _github_get(
                f"https://api.github.com/repos/{repo}", username=username, token=token
            )
            meta[repo] = {
                "stars": int(data.get("stargazers_count") or 0),
                "description": str(data.get("description") or ""),
                "topics": [str(t).lower() for t in (data.get("topics") or [])],
            }
        except (urllib.error.URLError, TimeoutError, ValueError):
            meta[repo] = {"stars": 0, "description": "", "topics": []}
    return meta


def classify_repo(repo: str, info: dict) -> str:
    if repo in REPO_DOMAIN_OVERRIDES:
        return REPO_DOMAIN_OVERRIDES[repo]
    blob = " ".join(
        [repo.lower(), info.get("description", "").lower(), *info.get("topics", [])]
    )
    if any(k in blob for k in ("recsys", "recommend", "eval", "benchmark", "ctr", "rank")):
        return "RecSys & Eval"
    if any(k in blob for k in ("rag", "memory", "chunk", "pdf", "knowledge graph", "graphrag")):
        return "RAG & Memory"
    if any(k in blob for k in ("search", "retriev", "bm25", "faiss", "vector", "index")):
        return "IR & Search"
    return "LLM & Agents"


def _format_stars(count: int) -> str:
    if count >= 1000:
        return f"{count / 1000:.1f}k"
    return str(count)


def _format_combined_stars(count: int) -> str:
    if count >= 1000:
        return f"{count / 1000:.1f}k+"
    return f"{count}+"


def _clean_title(title: str, max_len: int = 92) -> str:
    collapsed = " ".join(title.split())
    escaped = collapsed.replace("<", "&lt;").replace(">", "&gt;")
    if len(escaped) > max_len:
        escaped = escaped[: max_len - 1].rstrip() + "…"
    return escaped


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


def _recent_activity_badge(items: list[dict]) -> str:
    now = datetime.now(timezone.utc)
    day_cutoff = now - timedelta(hours=24)
    week_cutoff = now - timedelta(days=7)
    day_count = 0
    week_count = 0
    for item in items:
        ts = item.get("closed_at") or item.get("updated_at") or ""
        if not ts:
            continue
        try:
            dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        except ValueError:
            continue
        if dt >= day_cutoff:
            day_count += 1
        if dt >= week_cutoff:
            week_count += 1
    if day_count > 0:
        return f"+{day_count} today"
    if week_count > 0:
        return f"+{week_count} this week"
    return "verified fixes"


def render_impact_board_svg(
    mode: str,
    total_prs: int,
    repos_info: list[dict],
    latest_item: dict,
    activity_badge: str,
) -> str:
    t = THEMES[mode]
    unique_repos = len(repos_info)
    combined_stars = sum(r["stars"] for r in repos_info)
    combined_label = _format_combined_stars(combined_stars)

    latest_repo = _repo_from_item(latest_item).split("/", 1)[-1].upper()
    latest_num = latest_item.get("number")
    latest_date = (latest_item.get("closed_at") or latest_item.get("updated_at") or "")[:10]
    latest_text = html.escape(f"LATEST MERGED: {latest_repo} #{latest_num} · {latest_date}")

    # Domain counts
    domain_counts = {name: 0 for name, _ in DOMAINS}
    for r in repos_info:
        domain_counts[r["domain"]] = domain_counts.get(r["domain"], 0) + 1

    # Stacked bar segments across 824px with 4px gaps
    active_domains = [(name, color_key, domain_counts[name]) for name, color_key in DOMAINS if domain_counts[name] > 0]
    bar_total_w = 824
    gap = 4
    usable_w = bar_total_w - gap * max(0, len(active_domains) - 1)
    total_repo_sum = max(1, sum(c for _, _, c in active_domains))

    bar_rects: list[str] = []
    cur_x = 0
    for idx, (name, color_key, count) in enumerate(active_domains):
        if idx == len(active_domains) - 1:
            seg_w = max(8, bar_total_w - cur_x)
        else:
            seg_w = max(12, round(usable_w * count / total_repo_sum))
        rx = 4 if (idx == 0 or idx == len(active_domains) - 1) else 2
        bar_rects.append(
            f'      <rect x="{cur_x}" y="0" width="{seg_w}" height="8" rx="{rx}" fill="{t[color_key]}" />'
        )
        cur_x += seg_w + gap

    # Domain legend
    legend_x = [0, 170, 340, 486]
    legend_parts: list[str] = []
    for i, (name, color_key) in enumerate(DOMAINS):
        lx = legend_x[i]
        cnt = domain_counts[name]
        legend_parts.append(
            f'      <circle cx="{lx + 6}" cy="26" r="3.5" fill="{t[color_key]}" />\n'
            f'      <text x="{lx + 16}" y="30" fill="{t["text_secondary"]}" '
            f'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif" '
            f'font-size="11.5">{html.escape(name)} ({cnt})</text>'
        )

    # Marquee pills (top 16 repos by stars)
    domain_color_map = {name: color_key for name, color_key in DOMAINS}
    marquee_repos = sorted(repos_info, key=lambda r: (-r["stars"], r["short_name"].lower()))[:16]

    pill_layout: list[dict] = []
    px = 0
    for r in marquee_repos:
        stars_str = _format_stars(r["stars"])
        label_len = len(r["short_name"]) + len(stars_str) + 4
        w = max(106, round(label_len * 6.8 + 30))
        pill_layout.append(
            {
                "name": r["short_name"],
                "stars": stars_str,
                "color": t[domain_color_map[r["domain"]]],
                "x": px,
                "w": w,
            }
        )
        px += w + 10
    track_width = max(1, px)
    duration_sec = max(24, round(track_width / 62))

    def _render_track(offset_x: int) -> str:
        chunks: list[str] = []
        for it in pill_layout:
            safe_name = html.escape(it["name"])
            safe_stars = html.escape(it["stars"])
            chunks.append(
                f'        <g transform="translate({offset_x + it["x"]}, 0)">\n'
                f'          <rect x="0" y="0" width="{it["w"]}" height="28" rx="14" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1" />\n'
                f'          <circle cx="14" cy="14" r="3.2" fill="{it["color"]}" />\n'
                f'          <text x="24" y="18" fill="{t["text_primary"]}" font-family="ui-monospace, SFMono-Regular, \'SF Mono\', Menlo, Consolas, monospace" font-size="11" font-weight="500">{safe_name}</text>\n'
                f'          <text x="{it["w"] - 11}" y="18" text-anchor="end" fill="{t["text_muted"]}" font-family="ui-monospace, SFMono-Regular, \'SF Mono\', Menlo, Consolas, monospace" font-size="10.5">★ {safe_stars}</text>\n'
                f"        </g>"
            )
        return "\n".join(chunks)

    pills_markup = _render_track(0) + "\n" + _render_track(track_width)

    prs_x = 20 + len(str(total_prs)) * 17
    repos_x = 20 + len(str(unique_repos)) * 17
    stars_x = 18 + len(combined_label) * 15

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 248" width="880" height="248" role="img" aria-labelledby="title-{mode} desc-{mode}">
  <title id="title-{mode}">Open-Source Impact Board — {total_prs} Merged PRs across {unique_repos} Repos ({combined_label} Stars)</title>
  <desc id="desc-{mode}">Auto-synced open-source contribution impact board showing merged upstream PRs, repository reach, domain breakdown, and top contributed repositories.</desc>
  <defs>
    <clipPath id="board-clip-{mode}">
      <rect x="0.5" y="0.5" width="879" height="247" rx="12" />
    </clipPath>
    <clipPath id="ticker-clip-{mode}">
      <rect x="28" y="196" width="824" height="32" rx="6" />
    </clipPath>
    <linearGradient id="fade-left-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["bg"]}" stop-opacity="1" />
      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="fade-right-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["bg"]}" stop-opacity="0" />
      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="1" />
    </linearGradient>
    <style>
      @keyframes pulseRing {{
        0% {{ transform: scale(1); opacity: 0.65; }}
        70% {{ transform: scale(2.2); opacity: 0; }}
        100% {{ transform: scale(2.2); opacity: 0; }}
      }}
      @keyframes marqueeScroll {{
        0% {{ transform: translateX(0px); }}
        100% {{ transform: translateX(-{track_width}px); }}
      }}
      .pulse-ring {{
        transform-box: fill-box;
        transform-origin: center;
        animation: pulseRing 2.4s ease-out infinite;
      }}
      .ticker-track {{
        animation: marqueeScroll {duration_sec}s linear infinite;
      }}
    </style>
  </defs>

  <g clip-path="url(#board-clip-{mode})">
    <!-- Base card -->
    <rect x="0.5" y="0.5" width="879" height="247" rx="12" fill="{t["bg"]}" />

    <!-- Subtle top-right coordinate lattice -->
    <g fill="{t["dot_grid"]}" opacity="0.22">
      <circle cx="748" cy="24" r="1.1" /><circle cx="776" cy="24" r="1.1" /><circle cx="804" cy="24" r="1.1" /><circle cx="832" cy="24" r="1.1" /><circle cx="860" cy="24" r="1.1" />
      <circle cx="748" cy="48" r="1.1" /><circle cx="776" cy="48" r="1.1" /><circle cx="804" cy="48" r="1.1" /><circle cx="832" cy="48" r="1.1" /><circle cx="860" cy="48" r="1.1" />
    </g>

    <!-- Header bar -->
    <circle class="pulse-ring" cx="36" cy="29" r="4" fill="{t["green"]}" />
    <circle cx="36" cy="29" r="3.2" fill="{t["green"]}" />
    <text x="49" y="33" fill="{t["text_eyebrow"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="11" font-weight="600" letter-spacing="1.2">OPEN-SOURCE IMPACT · AUTO-SYNCED</text>
    <text x="852" y="33" text-anchor="end" fill="{t["text_muted"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="10.5">{latest_text}</text>

    <line x1="28" y1="48" x2="852" y2="48" stroke="{t["divider"]}" stroke-width="1" />

    <!-- 3 KPI Cards -->
    <g transform="translate(28, 60)">
      <rect x="0" y="0" width="264" height="66" rx="8" fill="{t["panel"]}" stroke="{t["divider"]}" stroke-width="1" />
      <text x="16" y="34" fill="{t["text_primary"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="26" font-weight="700">{total_prs}</text>
      <text x="{prs_x}" y="32" fill="{t["green"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="11" font-weight="600">{html.escape(activity_badge)}</text>
      <text x="16" y="54" fill="{t["text_muted"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="10.5" letter-spacing="0.6">MERGED UPSTREAM PRS</text>
    </g>

    <g transform="translate(308, 60)">
      <rect x="0" y="0" width="264" height="66" rx="8" fill="{t["panel"]}" stroke="{t["divider"]}" stroke-width="1" />
      <text x="16" y="34" fill="{t["text_primary"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="26" font-weight="700">{unique_repos}</text>
      <text x="{repos_x}" y="32" fill="{t["blue"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="11" font-weight="500">distinct repos</text>
      <text x="16" y="54" fill="{t["text_muted"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="10.5" letter-spacing="0.6">UPSTREAM REPOSITORIES</text>
    </g>

    <g transform="translate(588, 60)">
      <rect x="0" y="0" width="264" height="66" rx="8" fill="{t["panel"]}" stroke="{t["divider"]}" stroke-width="1" />
      <text x="16" y="34" fill="{t["text_primary"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="26" font-weight="700">{html.escape(combined_label)}</text>
      <text x="{stars_x}" y="32" fill="{t["amber"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="11" font-weight="600">★ reach</text>
      <text x="16" y="54" fill="{t["text_muted"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="10.5" letter-spacing="0.6">COMBINED REPO STARS</text>
    </g>

    <!-- Domain breakdown stacked bar -->
    <g transform="translate(28, 142)">
      <rect x="0" y="0" width="824" height="8" rx="4" fill="{t["divider"]}" />
{chr(10).join(bar_rects)}

      <!-- Legend -->
{chr(10).join(legend_parts)}

      <text x="824" y="30" text-anchor="end" fill="{t["text_muted"]}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="10.5">SYNCED DAILY VIA GITHUB ACTIONS</text>
    </g>

    <!-- Seamless Scrolling Marquee Ticker -->
    <g clip-path="url(#ticker-clip-{mode})">
      <g transform="translate(28, 198)">
        <g class="ticker-track">
{pills_markup}
        </g>
      </g>
    </g>

    <!-- Edge gradient fades -->
    <rect x="28" y="196" width="38" height="32" fill="url(#fade-left-{mode})" />
    <rect x="814" y="196" width="38" height="32" fill="url(#fade-right-{mode})" />
  </g>

  <rect x="0.5" y="0.5" width="879" height="247" rx="12" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
"""


def update_readme(readme_text: str, total_count: int, recent_block: str) -> str:
    if not COUNT_RE.search(readme_text) or not RECENT_RE.search(readme_text):
        raise ValueError("Required README markers (MERGED_COUNT / RECENT_PRS) not found.")

    updated = COUNT_RE.sub(lambda m: f"{m.group(1)}{total_count}{m.group(2)}", readme_text, count=1)
    updated = RECENT_RE.sub(lambda m: f"{m.group(1)}\n{recent_block}\n{m.group(2)}", updated, count=1)
    return updated


def _resolve_token() -> str | None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip() or None
    local_gh = Path(r"C:\Program Files\GitHub CLI\gh.exe")
    gh = str(local_gh) if local_gh.is_file() else shutil.which("gh")
    if not gh:
        return None
    try:
        out = subprocess.check_output(
            [gh, "auth", "token"],
            text=True,
            encoding="utf-8",
            stderr=subprocess.DEVNULL,
            timeout=5,
        ).strip()
        return out or None
    except (OSError, subprocess.SubprocessError):
        return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--username", default=os.environ.get("GITHUB_USERNAME", "TheCaptainUniverse"))
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    token = _resolve_token()
    total_count, all_items = fetch_all_merged_prs(args.username, token=token)
    if not all_items:
        print("No merged PRs returned; leaving files untouched.", file=sys.stderr)
        return 0

    unique_repo_names = sorted({_repo_from_item(item) for item in all_items})
    repo_meta = fetch_repo_metadata(unique_repo_names, username=args.username, token=token)
    repos_info = [
        {
            "full_name": repo,
            "short_name": repo.split("/", 1)[-1],
            "stars": repo_meta[repo]["stars"],
            "domain": classify_repo(repo, repo_meta[repo]),
        }
        for repo in unique_repo_names
    ]

    recent_block = format_pr_lines(all_items[: args.limit])
    original = README_PATH.read_text(encoding="utf-8")
    updated = update_readme(original, total_count, recent_block)

    activity_badge = _recent_activity_badge(all_items)
    dark_svg = render_impact_board_svg("dark", total_count, repos_info, all_items[0], activity_badge)
    light_svg = render_impact_board_svg("light", total_count, repos_info, all_items[0], activity_badge)

    if args.dry_run:
        combined = sum(r["stars"] for r in repos_info)
        print(f"Total merged upstream PRs: {total_count}")
        print(f"Unique upstream repos: {len(repos_info)} | Combined stars: {combined:,}")
        print(recent_block)
        return 0

    changed = False
    if updated != original:
        README_PATH.write_text(updated, encoding="utf-8")
        changed = True

    combined = sum(r["stars"] for r in repos_info)
    if combined == 0 and repos_info:
        print("Warning: repo star lookup returned 0 total stars; skipping SVG overwrite.", file=sys.stderr)
    else:
        ASSETS_DIR.mkdir(parents=True, exist_ok=True)
        for fname, content in (
            ("oss-board-dark.svg", dark_svg),
            ("oss-board-light.svg", light_svg),
        ):
            target = ASSETS_DIR / fname
            prev = target.read_text(encoding="utf-8") if target.exists() else ""
            if prev != content:
                target.write_text(content, encoding="utf-8")
                changed = True

    if not changed:
        print("README.md and impact boards are already up to date.")
        return 0

    combined = sum(r["stars"] for r in repos_info)
    print(f"Updated README.md and impact boards ({total_count} PRs, {len(repos_info)} repos, {combined:,} stars).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
