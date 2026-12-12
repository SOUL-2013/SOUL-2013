"""Generate the SOUL Technology Ecosystem and Developer Philosophy SVG illustrations."""

import math
from pathlib import Path


PROJECTS = [
    ("SOUL AI", "Intelligence Core", "#00F0FF"),
    ("SOUL Search", "Discovery Engine", "#38BDF8"),
    ("SOUL ID", "Unified Identity", "#60A5FA"),
    ("SOUL Learn", "Knowledge Hub", "#00F0FF"),
    ("SOUL Music", "Audio Experience", "#38BDF8"),
    ("SOULVERSE", "Virtual Universe", "#60A5FA"),
    ("SOUL CYBERGUARD", "Security Shield", "#00F0FF"),
    ("XERQON", "Next-Gen Engine", "#38BDF8"),
    ("SOUL Openworld", "Interactive World", "#60A5FA"),
    ("SOUL FARM", "Simulation Lab", "#00F0FF"),
]


def build_ecosystem_svg() -> str:
    cx, cy = 600, 270
    rx, ry = 410, 175
    nodes_svg = []
    lines_svg = []

    for idx, (name, subtitle, color) in enumerate(PROJECTS):
        angle = (2 * math.pi * idx) / len(PROJECTS) - math.pi / 2
        nx = cx + rx * math.cos(angle)
        ny = cy + ry * math.sin(angle)

        lines_svg.append(
            f'  <line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}" '
            f'stroke="{color}" stroke-opacity="0.35" stroke-width="1.4" stroke-dasharray="5 5"/>'
        )
        nodes_svg.append(
            f"""  <g transform="translate({nx:.1f}, {ny:.1f})">
    <rect x="-86" y="-26" width="172" height="52" rx="10" fill="#091736" stroke="{color}" stroke-width="1.4"/>
    <circle cx="-68" cy="0" r="4" fill="{color}">
      <animate attributeName="opacity" values="1;0.3;1" dur="{2.0 + (idx % 4) * 0.4:.1f}s" repeatCount="indefinite"/>
    </circle>
    <text x="6" y="-3" text-anchor="middle" fill="#F8FAFC" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700">{name}</text>
    <text x="6" y="14" text-anchor="middle" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="10.5">{subtitle}</text>
  </g>"""
        )

    lines_block = "\n".join(lines_svg)
    nodes_block = "\n".join(nodes_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 540" width="1200" height="540" role="img" aria-label="SOUL Technology Ecosystem Architecture">
  <defs>
    <linearGradient id="ecoBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#030712"/>
      <stop offset="100%" stop-color="#081533"/>
    </linearGradient>
    <radialGradient id="ecoCore" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F0FF" stop-opacity="0.4"/>
      <stop offset="60%" stop-color="#1E6BFF" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#030712" stop-opacity="0"/>
    </radialGradient>
    <pattern id="ecoGrid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#1E3A8A" stroke-width="0.5" stroke-opacity="0.28"/>
    </pattern>
  </defs>

  <rect x="6" y="6" width="1188" height="528" rx="16" fill="url(#ecoBg)" stroke="#1E40AF" stroke-width="1.5"/>
  <rect x="6" y="6" width="1188" height="528" rx="16" fill="url(#ecoGrid)"/>
  <circle cx="600" cy="270" r="240" fill="url(#ecoCore)"/>

  <!-- Title -->
  <text x="600" y="42" text-anchor="middle" fill="#F8FAFC" font-family="'JetBrains Mono', monospace" font-size="16" font-weight="700" letter-spacing="1.8">
    SOUL ECOSYSTEM // SOUMADIP ORBIT UNIVERSAL LABS
  </text>

  <!-- Orbit Guide Ring -->
  <ellipse cx="600" cy="270" rx="410" ry="175" fill="none" stroke="#1E6BFF" stroke-opacity="0.25" stroke-width="1.2" stroke-dasharray="10 8"/>

  <!-- Spokes -->
{lines_block}

  <!-- Central Hub -->
  <g transform="translate(600, 270)">
    <circle r="76" fill="#07122B" stroke="#00F0FF" stroke-width="2"/>
    <circle r="64" fill="none" stroke="#1E6BFF" stroke-width="1.2" stroke-dasharray="12 6">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="22s" repeatCount="indefinite"/>
    </circle>
    <text x="0" y="-4" text-anchor="middle" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="22" font-weight="800" letter-spacing="3">SOUL</text>
    <text x="0" y="18" text-anchor="middle" fill="#CBD5E1" font-family="'Segoe UI', sans-serif" font-size="10.5">ORBIT LABS</text>
  </g>

  <!-- Project Nodes -->
{nodes_block}
</svg>
"""


PHILOSOPHY_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="Developer Philosophy Illustration">
  <defs>
    <linearGradient id="philBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#030712"/>
      <stop offset="100%" stop-color="#091635"/>
    </linearGradient>
  </defs>

  <rect x="6" y="6" width="1188" height="328" rx="16" fill="url(#philBg)" stroke="#1E40AF" stroke-width="1.5"/>
  <text x="600" y="46" text-anchor="middle" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="15" font-weight="700" letter-spacing="1.6">
    ENGINEERING PHILOSOPHY // CORE PRINCIPLES
  </text>

  <!-- Connecting Flow Line -->
  <line x1="150" y1="175" x2="1050" y2="175" stroke="#1E6BFF" stroke-width="2" stroke-dasharray="6 6"/>
  <circle cx="150" cy="175" r="5" fill="#00F0FF">
    <animate attributeName="cx" values="150;1050;150" dur="7s" repeatCount="indefinite"/>
  </circle>

  <!-- Pillar 1 -->
  <g transform="translate(56, 86)">
    <rect x="0" y="0" width="250" height="205" rx="12" fill="#0A1736" stroke="#00F0FF" stroke-width="1.3"/>
    <text x="20" y="34" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700">01 // CURIOSITY FIRST</text>
    <text x="20" y="64" fill="#F8FAFC" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="700">Question &amp; Explore</text>
    <text x="20" y="96" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">Every complex system begins</text>
    <text x="20" y="116" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">with a simple question and</text>
    <text x="20" y="136" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">willingness to experiment.</text>
    <rect x="20" y="168" width="90" height="4" rx="2" fill="#00F0FF"/>
  </g>

  <!-- Pillar 2 -->
  <g transform="translate(334, 86)">
    <rect x="0" y="0" width="250" height="205" rx="12" fill="#0A1736" stroke="#38BDF8" stroke-width="1.3"/>
    <text x="20" y="34" fill="#38BDF8" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700">02 // CLEAN DESIGN</text>
    <text x="20" y="64" fill="#F8FAFC" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="700">Build with Clarity</text>
    <text x="20" y="96" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">Readable code and intuitive</text>
    <text x="20" y="116" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">interfaces turn ideas into</text>
    <text x="20" y="136" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">usable experiences.</text>
    <rect x="20" y="168" width="90" height="4" rx="2" fill="#38BDF8"/>
  </g>

  <!-- Pillar 3 -->
  <g transform="translate(612, 86)">
    <rect x="0" y="0" width="250" height="205" rx="12" fill="#0A1736" stroke="#60A5FA" stroke-width="1.3"/>
    <text x="20" y="34" fill="#60A5FA" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700">03 // ITERATIVE GROWTH</text>
    <text x="20" y="64" fill="#F8FAFC" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="700">Learn in Public</text>
    <text x="20" y="96" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">Progress comes from small,</text>
    <text x="20" y="116" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">consistent iterations and</text>
    <text x="20" y="136" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">honest self-improvement.</text>
    <rect x="20" y="168" width="90" height="4" rx="2" fill="#60A5FA"/>
  </g>

  <!-- Pillar 4 -->
  <g transform="translate(890, 86)">
    <rect x="0" y="0" width="250" height="205" rx="12" fill="#0A1736" stroke="#00F0FF" stroke-width="1.3"/>
    <text x="20" y="34" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700">04 // ECOSYSTEM MINDSET</text>
    <text x="20" y="64" fill="#F8FAFC" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="700">Connect Everything</text>
    <text x="20" y="96" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">Tools, AI, web, and worlds</text>
    <text x="20" y="116" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">work best when designed as</text>
    <text x="20" y="136" fill="#94A3B8" font-family="'Segoe UI', sans-serif" font-size="13">one cohesive ecosystem.</text>
    <rect x="20" y="168" width="90" height="4" rx="2" fill="#00F0FF"/>
  </g>
</svg>
"""


def generate_ecosystem_assets(assets_dir: Path) -> list[Path]:
    assets_dir.mkdir(parents=True, exist_ok=True)
    eco_path = assets_dir / "soul-ecosystem.svg"
    phil_path = assets_dir / "philosophy-orbit.svg"
    eco_path.write_text(build_ecosystem_svg().strip() + "\n", encoding="utf-8")
    phil_path.write_text(PHILOSOPHY_SVG.strip() + "\n", encoding="utf-8")
    return [eco_path, phil_path]


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    for p in generate_ecosystem_assets(out_dir):
        print(f"Generated {p}")
