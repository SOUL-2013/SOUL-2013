"""Generate custom SVG ribbon decorations and initial contribution snake preview."""

from pathlib import Path


BADGE_RIBBON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 64" width="1200" height="64" role="img" aria-label="SOUL-2013 Identity Ribbon">
  <defs>
    <linearGradient id="ribbonGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#050C1F"/>
      <stop offset="50%" stop-color="#0A1B42"/>
      <stop offset="100%" stop-color="#050C1F"/>
    </linearGradient>
  </defs>

  <rect x="40" y="10" width="1120" height="44" rx="22" fill="url(#ribbonGrad)" stroke="#1E6BFF" stroke-width="1.2"/>
  <circle cx="72" cy="32" r="5" fill="#00F0FF">
    <animate attributeName="opacity" values="1;0.25;1" dur="2s" repeatCount="indefinite"/>
  </circle>
  <circle cx="1128" cy="32" r="5" fill="#00F0FF">
    <animate attributeName="opacity" values="0.25;1;0.25" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="600" y="37" text-anchor="middle" fill="#E0F2FE" font-family="'JetBrains Mono', monospace" font-size="13.5" font-weight="600" letter-spacing="2">
    YOUNG DEVELOPER  •  WEB CREATOR  •  FUTURE TECH INNOVATOR  •  SOUL ECOSYSTEM
  </text>
</svg>
"""


def build_snake_preview_svg() -> str:
    cols, rows = 44, 7
    cell = 16
    gap = 3
    start_x, start_y = 24, 24
    cells = []
    for c in range(cols):
        for r in range(rows):
            x = start_x + c * (cell + gap)
            y = start_y + r * (cell + gap)
            # Deterministic subtle pattern
            tone = "#0B1938"
            if (c * 7 + r * 3) % 11 == 0:
                tone = "#1E40AF"
            elif (c * 5 + r * 2) % 13 == 0:
                tone = "#0284C7"
            cells.append(f'  <rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{tone}"/>')

    cells_block = "\n".join(cells)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 180" width="880" height="180" role="img" aria-label="Contribution Snake Animation Preview">
  <rect x="4" y="4" width="872" height="172" rx="12" fill="#040918" stroke="#1E3A8A" stroke-width="1.2"/>
{cells_block}
  <!-- Animated Cyber Snake -->
  <g>
    <rect x="24" y="62" width="16" height="16" rx="4" fill="#00F0FF"/>
    <rect x="43" y="62" width="16" height="16" rx="4" fill="#38BDF8"/>
    <rect x="62" y="62" width="16" height="16" rx="4" fill="#1E6BFF"/>
    <rect x="81" y="62" width="16" height="16" rx="4" fill="#1D4ED8"/>
    <animateTransform attributeName="transform" type="translate" values="0,0; 720,0; 720,38; 0,38; 0,0" dur="10s" repeatCount="indefinite"/>
  </g>
  <text x="440" y="166" text-anchor="middle" fill="#64748B" font-family="'JetBrains Mono', monospace" font-size="11">
    CONTRIBUTION SNAKE PREVIEW — RUN .github/workflows/snake.yml ON GITHUB TO SYNC LIVE ACTIVITY
  </text>
</svg>
"""


def generate_decorations(repo_root: Path) -> list[Path]:
    assets_dir = repo_root / "assets"
    dist_dir = repo_root / "dist"
    assets_dir.mkdir(parents=True, exist_ok=True)
    dist_dir.mkdir(parents=True, exist_ok=True)

    ribbon_path = assets_dir / "badge-decorations.svg"
    snake_path = dist_dir / "github-contribution-grid-snake-dark.svg"

    ribbon_path.write_text(BADGE_RIBBON_SVG.strip() + "\n", encoding="utf-8")
    snake_path.write_text(build_snake_preview_svg().strip() + "\n", encoding="utf-8")
    return [ribbon_path, snake_path]


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    for p in generate_decorations(root):
        print(f"Generated {p}")
