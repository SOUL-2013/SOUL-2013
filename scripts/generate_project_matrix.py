"""Generate the animated SOUL Project Universe Matrix SVG."""

import html
from pathlib import Path


MATRIX_CARDS = [
    ("01", "SOUL AI", "Concept & Architecture", "#00F0FF"),
    ("02", "SOUL Search", "Concept & UI Exploration", "#38BDF8"),
    ("03", "SOUL ID", "System Design", "#60A5FA"),
    ("04", "SOUL Learn", "Concept & Curriculum", "#00F0FF"),
    ("05", "SOUL Music", "Concept & Web UI Study", "#38BDF8"),
    ("06", "SOULVERSE", "Vision & Worldbuilding", "#60A5FA"),
    ("07", "SOUL CYBERGUARD", "Concept & Security", "#00F0FF"),
    ("08", "XERQON", "Experimental Concept", "#38BDF8"),
    ("09", "SOUL Openworld", "Game Design Concept", "#60A5FA"),
    ("10", "SOUL FARM", "Simulation Concept", "#00F0FF"),
]


def build_project_matrix_svg() -> str:
    cards_svg = []
    cols = 2
    card_w = 556
    card_h = 84
    gap_x = 24
    gap_y = 16
    start_x = 32
    start_y = 74

    for idx, (num, title, stage, color) in enumerate(MATRIX_CARDS):
        row = idx // cols
        col = idx % cols
        x = start_x + col * (card_w + gap_x)
        y = start_y + row * (card_h + gap_y)
        dur = 2.2 + (idx % 5) * 0.4
        safe_title = html.escape(title)
        safe_stage = html.escape(stage)

        cards_svg.append(
            f"""  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="{card_w}" height="{card_h}" rx="12" fill="#081430" stroke="#1E40AF" stroke-width="1.2"/>
    <rect x="0" y="14" width="4" height="56" rx="2" fill="{color}"/>
    <circle cx="32" cy="42" r="16" fill="#0C1E46" stroke="{color}" stroke-width="1.3"/>
    <text x="32" y="46.5" text-anchor="middle" fill="{color}" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700">{num}</text>
    <text x="64" y="34" fill="#F8FAFC" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="700">{safe_title}</text>
    <text x="64" y="57" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="12">STAGE: {safe_stage}</text>
    <circle cx="526" cy="42" r="4.5" fill="{color}">
      <animate attributeName="opacity" values="1;0.25;1" dur="{dur:.1f}s" repeatCount="indefinite"/>
    </circle>
  </g>"""
        )

    cards_block = "\n".join(cards_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 580" width="1200" height="580" role="img" aria-label="SOUL Project Universe Matrix">
  <defs>
    <linearGradient id="matBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#030712"/>
      <stop offset="100%" stop-color="#091635"/>
    </linearGradient>
    <pattern id="matGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1E3A8A" stroke-width="0.5" stroke-opacity="0.25"/>
    </pattern>
  </defs>

  <rect x="6" y="6" width="1188" height="568" rx="16" fill="url(#matBg)" stroke="#1E40AF" stroke-width="1.5"/>
  <rect x="6" y="6" width="1188" height="568" rx="16" fill="url(#matGrid)"/>

  <text x="600" y="44" text-anchor="middle" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="15" font-weight="700" letter-spacing="1.6">
    SOUL PROJECT UNIVERSE MATRIX // 10 ACTIVE CONCEPTS
  </text>

{cards_block}
</svg>
"""


def generate_project_matrix(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_project_matrix_svg().strip() + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "project-matrix.svg"
    generate_project_matrix(out)
    print(f"Generated {out}")
