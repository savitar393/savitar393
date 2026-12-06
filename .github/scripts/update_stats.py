#!/usr/bin/env python3
"""Generate dark and light animated GitHub Stats SVGs using the GitHub GraphQL API."""

import argparse
import json
import math
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seasonal_theme import SEASON_PALETTES, resolve_season

USERNAME = os.environ.get("GITHUB_USERNAME", "savitar393")
DISPLAY_NAME = os.environ.get("DISPLAY_NAME", "Rafah Taqy")

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers {
      totalCount
    }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      totalPullRequestReviewContributions
    }
    repositoriesContributedTo(
      first: 1
      contributionTypes: [COMMIT, ISSUE, PULL_REQUEST, REPOSITORY]
    ) {
      totalCount
    }
    pullRequests(first: 1) {
      totalCount
    }
    openIssues: issues(states: OPEN) {
      totalCount
    }
    closedIssues: issues(states: CLOSED) {
      totalCount
    }
    repositories(
      first: 100
      ownerAffiliations: OWNER
      isFork: false
      orderBy: {direction: DESC, field: STARGAZERS}
    ) {
      nodes {
        stargazers {
          totalCount
        }
      }
    }
  }
}
"""


def exponential_cdf(x: float) -> float:
    return 1.0 - (2.0 ** (-x))


def log_normal_cdf(x: float) -> float:
    return x / (1.0 + x)


def calculate_rank(commits: int, prs: int, issues: int, reviews: int, stars: int, followers: int):
    """Matches github-readme-stats rank calculation."""
    weights = [
        (2.0, exponential_cdf(commits / 250.0)),
        (3.0, exponential_cdf(prs / 50.0)),
        (1.0, exponential_cdf(issues / 25.0)),
        (1.0, exponential_cdf(reviews / 2.0)),
        (4.0, log_normal_cdf(stars / 50.0)),
        (1.0, log_normal_cdf(followers / 10.0)),
    ]
    total_weight = sum(w for w, _ in weights)
    score = sum(w * v for w, v in weights) / total_weight
    rank_percentile = 100.0 * (1.0 - score)

    thresholds = [1, 12.5, 25, 37.5, 50, 62.5, 75, 87.5, 100]
    levels = ["S", "A+", "A", "A-", "B+", "B", "B-", "C+", "C"]
    level = levels[-1]
    for t, lv in zip(thresholds, levels):
        if rank_percentile <= t:
            level = lv
            break
    return level, max(5.0, min(99.0, rank_percentile))


def format_number(n: int) -> str:
    if n >= 1000:
        val = n / 1000.0
        return f"{val:.1f}k" if val < 10 else f"{int(round(val))}k"
    return str(n)


def fetch_github_stats(username: str, token: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "savitar393-profile-stats",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")

    user = data["data"]["user"]
    contrib = user["contributionsCollection"]
    commits = contrib["totalCommitContributions"] + contrib["restrictedContributionsCount"]
    reviews = contrib["totalPullRequestReviewContributions"]
    prs = user["pullRequests"]["totalCount"]
    issues = user["openIssues"]["totalCount"] + user["closedIssues"]["totalCount"]
    contributed = user["repositoriesContributedTo"]["totalCount"]
    stars = sum(node["stargazers"]["totalCount"] for node in user["repositories"]["nodes"])
    followers = user["followers"]["totalCount"]

    rank_level, percentile = calculate_rank(commits, prs, issues, reviews, stars, followers)
    return {
        "stars": stars,
        "commits": commits,
        "prs": prs,
        "issues": issues,
        "contributed": contributed,
        "rank": rank_level,
        "percentile": percentile,
    }


def render_stats_svg(stats: dict, theme: str, season: str = "winter") -> str:
    p = SEASON_PALETTES[season][theme]
    bg = p["stats_bg1"]
    bg2 = p["stats_bg2"]
    border = p["stats_border"]
    title_color = p["stats_title"]
    icon_color = p["stats_icon"]
    text_color = p["stats_text"]
    value_color = p["stats_value"]
    ring_track = p["stats_ring_track"]
    ring_color = p["stats_ring1"]
    ring_color2 = p["stats_ring2"]

    radius = 40.0
    circumference = 2.0 * math.pi * radius
    progress = max(0.08, min(0.98, 1.0 - (stats["percentile"] / 100.0)))
    dash_offset = circumference * (1.0 - progress)

    rows = [
        (
            "Total Stars Earned:",
            format_number(stats["stars"]),
            '<path fill-rule="evenodd" d="M8 .25a.75.75 0 01.673.418l1.882 3.815 4.21.612a.75.75 0 01.416 1.279l-3.046 2.97.719 4.192a.75.75 0 01-1.088.791L8 12.347l-3.766 1.98a.75.75 0 01-1.088-.79l.72-4.194L.818 6.374a.75.75 0 01.416-1.28l4.21-.611L7.327.668A.75.75 0 018 .25zm0 2.445L6.615 5.5a.75.75 0 01-.564.41l-3.097.45 2.24 2.184a.75.75 0 01.216.664l-.528 3.084 2.769-1.456a.75.75 0 01.698 0l2.77 1.456-.53-3.084a.75.75 0 01.216-.664l2.24-2.183-3.096-.45a.75.75 0 01-.564-.41L8 2.694v.001z"/>',
        ),
        (
            "Total Commits (last year):",
            format_number(stats["commits"]),
            '<path fill-rule="evenodd" d="M1.643 3.143L.427 1.927A.25.25 0 000 2.104V5.75c0 .138.112.25.25.25h3.646a.25.25 0 00.177-.427L2.715 4.215a6.5 6.5 0 11-1.18 4.458.75.75 0 10-1.493.154 8.001 8.001 0 101.6-5.684zM7.75 4a.75.75 0 01.75.75v2.992l2.028.812a.75.75 0 01-.557 1.392l-2.5-1A.75.75 0 017 8.25v-3.5A.75.75 0 017.75 4z"/>',
        ),
        (
            "Total PRs:",
            format_number(stats["prs"]),
            '<path fill-rule="evenodd" d="M7.177 3.073L9.573.677A.25.25 0 0110 .854v4.792a.25.25 0 01-.427.177L7.177 3.427a.25.25 0 010-.354zM3.75 2.5a.75.75 0 100 1.5.75.75 0 000-1.5zm-2.25.75a2.25 2.25 0 113 2.122v5.256a2.251 2.251 0 11-1.5 0V5.372A2.25 2.25 0 011.5 3.25zM11 2.5h-1V4h1a1 1 0 011 1v5.628a2.251 2.251 0 101.5 0V5A2.5 2.5 0 0011 2.5zm1 10.25a.75.75 0 111.5 0 .75.75 0 01-1.5 0zM3.75 12a.75.75 0 100 1.5.75.75 0 000-1.5z"/>',
        ),
        (
            "Total Issues:",
            format_number(stats["issues"]),
            '<path fill-rule="evenodd" d="M8 1.5a6.5 6.5 0 100 13 6.5 6.5 0 000-13zM0 8a8 8 0 1116 0A8 8 0 010 8zm9 3a1 1 0 11-2 0 1 1 0 012 0zm-.25-6.25a.75.75 0 00-1.5 0v3.5a.75.75 0 001.5 0v-3.5z"/>',
        ),
        (
            "Contributed to (last year):",
            format_number(stats["contributed"]),
            '<path fill-rule="evenodd" d="M2 2.5A2.5 2.5 0 014.5 0h8.75a.75.75 0 01.75.75v12.5a.75.75 0 01-.75.75h-2.5a.75.75 0 110-1.5h1.75v-2h-8a1 1 0 00-.714 1.7.75.75 0 01-1.072 1.05A2.495 2.495 0 012 11.5v-9zm10.5-1V9h-8c-.356 0-.694.074-1 .208V2.5a1 1 0 011-1h8zM5 12.25v3.25a.25.25 0 00.4.2l1.45-1.087a.25.25 0 01.3 0L8.6 15.7a.25.25 0 00.4-.2v-3.25a.25.25 0 00-.25-.25h-3.5a.25.25 0 00-.25.25z"/>',
        ),
    ]

    row_svgs = []
    for idx, (label, val, icon_path) in enumerate(rows):
        y = idx * 25
        delay = 280 + idx * 120
        row_svgs.append(
            f"""    <g transform="translate(0, {y})">
      <g class="stagger" style="animation-delay: {delay}ms" transform="translate(25, 0)">
        <svg class="icon" viewBox="0 0 16 16" width="16" height="16" fill="{icon_color}">
          {icon_path}
        </svg>
        <text class="stat bold" x="25" y="12.5">{label}</text>
        <text class="stat value bold" x="215" y="12.5">{val}</text>
      </g>
    </g>"""
        )

    rows_joined = "\n".join(row_svgs)
    title_text = f"{DISPLAY_NAME}'s GitHub Stats"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="467" height="195" viewBox="0 0 467 195" fill="none" role="img" aria-label="{title_text}">
  <title>{title_text}</title>
  <defs>
    <linearGradient id="stats-bg-{theme}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="ring-grad-{theme}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{ring_color}"/>
      <stop offset="100%" stop-color="{ring_color2}"/>
    </linearGradient>
  </defs>
  <style>
    .header {{
      font: 600 18px -apple-system, BlinkMacSystemFont, 'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif;
      fill: {title_color};
      animation: fadeIn 0.7s ease-in-out forwards;
    }}
    .stat {{
      font: 600 14px -apple-system, BlinkMacSystemFont, 'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif;
      fill: {text_color};
    }}
    .value {{
      fill: {value_color};
    }}
    .bold {{ font-weight: 700; }}
    .stagger {{
      opacity: 0;
      animation: fadeIn 0.45s ease-in-out forwards;
    }}
    .rank-text {{
      font: 800 24px -apple-system, BlinkMacSystemFont, 'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif;
      fill: {value_color};
      animation: scaleIn 0.45s ease-in-out forwards;
    }}
    .rank-rim {{
      stroke: {ring_track};
      fill: none;
      stroke-width: 6;
    }}
    .rank-progress {{
      stroke: url(#ring-grad-{theme});
      fill: none;
      stroke-width: 6;
      stroke-dasharray: {circumference:.2f};
      stroke-linecap: round;
      transform-origin: -10px 8px;
      transform: rotate(-90deg);
      animation: ringDraw 1.15s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }}
    @keyframes ringDraw {{
      from {{ stroke-dashoffset: {circumference:.2f}; }}
      to {{ stroke-dashoffset: {dash_offset:.2f}; }}
    }}
    @keyframes scaleIn {{
      from {{ transform: translate(-5px, 5px) scale(0.5); opacity: 0; }}
      to {{ transform: translate(-5px, 5px) scale(1); opacity: 1; }}
    }}
    @keyframes fadeIn {{
      from {{ opacity: 0; }}
      to {{ opacity: 1; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .header, .stagger, .rank-text, .rank-progress {{ animation: none; opacity: 1; }}
      .rank-progress {{ stroke-dashoffset: {dash_offset:.2f}; }}
      .rank-text {{ transform: translate(-5px, 5px); }}
    }}
  </style>

  <rect x="0.5" y="0.5" rx="10" height="194" width="466" fill="url(#stats-bg-{theme})" stroke="{border}" stroke-width="1"/>

  <g transform="translate(25, 35)">
    <text x="0" y="0" class="header">{title_text}</text>
  </g>

  <g transform="translate(0, 55)">
    <g transform="translate(384, 48)">
      <circle class="rank-rim" cx="-10" cy="8" r="40"/>
      <circle class="rank-progress" cx="-10" cy="8" r="40"/>
      <g class="rank-text">
        <text x="-5" y="3" alignment-baseline="central" dominant-baseline="central" text-anchor="middle">{stats["rank"]}</text>
      </g>
    </g>
{rows_joined}
  </g>
</svg>
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--username", default=USERNAME)
    parser.add_argument("--out-dir", default="assets")
    parser.add_argument("--season", default=os.environ.get("SEASON", "auto"))
    parser.add_argument("--date", default=None)
    parser.add_argument("--stars", type=int)
    parser.add_argument("--commits", type=int)
    parser.add_argument("--prs", type=int)
    parser.add_argument("--issues", type=int)
    parser.add_argument("--contributed", type=int)
    parser.add_argument("--followers", type=int, default=7)
    parser.add_argument("--reviews", type=int, default=0)
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN")
    if token and args.commits is None:
        stats = fetch_github_stats(args.username, token)
    elif args.commits is not None:
        rank, percentile = calculate_rank(
            args.commits,
            args.prs or 0,
            args.issues or 0,
            args.reviews,
            args.stars or 0,
            args.followers,
        )
        stats = {
            "stars": args.stars or 0,
            "commits": args.commits,
            "prs": args.prs or 0,
            "issues": args.issues or 0,
            "contributed": args.contributed or 0,
            "rank": rank,
            "percentile": percentile,
        }
    else:
        raise SystemExit("Provide GITHUB_TOKEN env var or explicit stat CLI arguments.")

    season = resolve_season(args.season, args.date)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        target = out_dir / f"github-stats-{theme}.svg"
        target.write_text(render_stats_svg(stats, theme, season), encoding="utf-8", newline="\n")
        print(f"Wrote {target} (season={season}, rank={stats['rank']}, commits={stats['commits']})")


if __name__ == "__main__":
    main()
