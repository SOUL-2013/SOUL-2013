"""Generate the animated Live GitHub Telemetry HUD SVG.

When run locally without GitHub API access, renders honest 'SYNC ON GITHUB'
placeholders. When run inside GitHub Actions (update-stats.yml) with
GITHUB_USERNAME set, fetches live public GitHub stats via urllib.
"""

import json
import os
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


def fetch_github_telemetry(username: str) -> dict[str, str]:
    headers = {"User-Agent": "SOUL-2013-Profile-Telemetry", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        user_req = Request(f"https://api.github.com/users/{username}", headers=headers)
        with urlopen(user_req, timeout=10) as resp:
            user_data = json.loads(resp.read().decode("utf-8"))

        repos_req = Request(
            f"https://api.github.com/users/{username}/repos?per_page=100&type=owner",
            headers=headers,
        )
        with urlopen(repos_req, timeout=10) as resp:
            repos_data = json.loads(resp.read().decode("utf-8"))

        total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos_data if isinstance(r, dict))
        total_forks = sum(int(r.get("forks_count", 0)) for r in repos_data if isinstance(r, dict))

        return {
            "repos": str(user_data.get("public_repos", 0)),
            "stars": str(total_stars),
            "followers": str(user_data.get("followers", 0)),
            "forks": str(total_forks),
            "status": "LIVE SYNCED",
        }
    except (URLError, TimeoutError, ValueError, KeyError):
        return {
            "repos": "SYNC",
            "stars": "SYNC",
            "followers": "SYNC",
            "forks": "SYNC",
            "status": "RUN ACTION TO SYNC",
        }


def build_telemetry_svg(username: str, metrics: dict[str, str]) -> str:
    cards = [
        ("TOTAL STARS", metrics["stars"], "#00F0FF"),
        ("PUBLIC REPOS", metrics["repos"], "#38BDF8"),
        ("FOLLOWERS", metrics["followers"], "#60A5FA"),
        ("TOTAL FORKS", metrics["forks"], "#00F0FF"),
    ]

    card_svg = []
    for idx, (label, value, color) in enumerate(cards):
        x = 34 + idx * 288
        card_svg.append(
            f"""  <g transform="translate({x}, 78)">
    <rect x="0" y="0" width="268" height="122" rx="12" fill="#081430" stroke="{color}" stroke-opacity="0.7" stroke-width="1.3"/>
    <circle cx="24" cy="24" r="4" fill="{color}">
      <animate attributeName="opacity" values="1;0.25;1" dur="{1.8 + idx * 0.3:.1f}s" repeatCount="indefinite"/>
    </circle>
    <text x="38" y="28.5" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="11.5" font-weight="700" letter-spacing="1">{label}</text>
    <text x="134" y="82" text-anchor="middle" fill="#F8FAFC" font-family="'Segoe UI', sans-serif" font-size="34" font-weight="800">{value}</text>
    <rect x="24" y="102" width="220" height="4" rx="2" fill="#0F234A"/>
    <rect x="24" y="102" width="90" height="4" rx="2" fill="{color}">
      <animate attributeName="x" values="24;154;24" dur="{3.2 + idx * 0.4:.1f}s" repeatCount="indefinite"/>
    </rect>
  </g>"""
        )

    cards_block = "\n".join(card_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 226" width="1200" height="226" role="img" aria-label="SOUL-2013 Live GitHub Telemetry">
  <defs>
    <linearGradient id="telBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#030712"/>
      <stop offset="100%" stop-color="#081533"/>
    </linearGradient>
  </defs>

  <rect x="6" y="6" width="1188" height="214" rx="16" fill="url(#telBg)" stroke="#1E40AF" stroke-width="1.5"/>

  <text x="34" y="46" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="14" font-weight="700" letter-spacing="1.4">
    GITHUB TELEMETRY // @{username}
  </text>
  <text x="1166" y="46" text-anchor="end" fill="#7DD3FC" font-family="'JetBrains Mono', monospace" font-size="12">
    STATUS: {metrics["status"]}
  </text>

{cards_block}
</svg>
"""


def generate_telemetry(output_path: Path, fetch_live: bool = False) -> Path:
    username = os.environ.get("GITHUB_REPOSITORY_OWNER", "SOUL-2013")
    if fetch_live:
        metrics = fetch_github_telemetry(username)
    else:
        metrics = {
            "repos": "SYNC",
            "stars": "SYNC",
            "followers": "SYNC",
            "forks": "SYNC",
            "status": "RUN ACTION TO SYNC",
        }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_telemetry_svg(username, metrics).strip() + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    live = os.environ.get("FETCH_LIVE_STATS", "0") == "1"
    out = Path(__file__).resolve().parent.parent / "assets" / "telemetry-hud.svg"
    generate_telemetry(out, fetch_live=live)
    print(f"Generated {out}")
