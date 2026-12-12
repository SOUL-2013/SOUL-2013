"""Generate an animated 3D Isometric Contribution Commit Skyline SVG with up-and-down wave motion."""

from pathlib import Path


def iso_project(gx: float, gy: float, gz: float, origin_x: float = 600.0, origin_y: float = 250.0) -> tuple[float, float]:
    """Project 3D grid coordinates (gx, gy, gz) into 2D isometric SVG coordinates."""
    sx = (gx - gy) * 20.0
    sy = (gx + gy) * 10.0 - gz
    return origin_x + sx, origin_y + sy


def build_3d_bar(gx: int, gy: int, base_h: float, max_lift: float, delay: float, palette: tuple[str, str, str]) -> str:
    top_col, left_col, right_col = palette
    w = 0.72

    # Base footprint corners at z=0 and top at z=base_h
    p_top_n = iso_project(gx, gy, base_h)
    p_top_e = iso_project(gx + w, gy, base_h)
    p_top_s = iso_project(gx + w, gy + w, base_h)
    p_top_w = iso_project(gx, gy + w, base_h)

    p_bot_e = iso_project(gx + w, gy, 0)
    p_bot_s = iso_project(gx + w, gy + w, 0)
    p_bot_w = iso_project(gx, gy + w, 0)

    top_pts = f"{p_top_n[0]:.1f},{p_top_n[1]:.1f} {p_top_e[0]:.1f},{p_top_e[1]:.1f} {p_top_s[0]:.1f},{p_top_s[1]:.1f} {p_top_w[0]:.1f},{p_top_w[1]:.1f}"
    left_pts = f"{p_top_w[0]:.1f},{p_top_w[1]:.1f} {p_top_s[0]:.1f},{p_top_s[1]:.1f} {p_bot_s[0]:.1f},{p_bot_s[1]:.1f} {p_bot_w[0]:.1f},{p_bot_w[1]:.1f}"
    right_pts = f"{p_top_s[0]:.1f},{p_top_s[1]:.1f} {p_top_e[0]:.1f},{p_top_e[1]:.1f} {p_bot_e[0]:.1f},{p_bot_e[1]:.1f} {p_bot_s[0]:.1f},{p_bot_s[1]:.1f}"

    return f"""  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-{max_lift:.1f}; 0,0" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>
    <polygon points="{left_pts}" fill="{left_col}" stroke="#020611" stroke-width="0.6"/>
    <polygon points="{right_pts}" fill="{right_col}" stroke="#020611" stroke-width="0.6"/>
    <polygon points="{top_pts}" fill="{top_col}" stroke="#020611" stroke-width="0.6"/>
  </g>"""


def build_3d_contrib_svg() -> str:
    cols, rows = 14, 7
    palettes = [
        ("#0F2A5E", "#0A1C42", "#06112B"),
        ("#1D4ED8", "#1E40AF", "#172554"),
        ("#0284C7", "#0369A1", "#0C4A6E"),
        ("#38BDF8", "#0284C7", "#075985"),
        ("#00F0FF", "#06B6D4", "#0E7490"),
    ]

    bars = []
    # Draw back-to-front (painter's algorithm: increasing gx + gy)
    coords = sorted(((gx, gy) for gx in range(cols) for gy in range(rows)), key=lambda p: (p[0] + p[1], p[0]))

    for gx, gy in coords:
        # Deterministic commit-like height distribution
        level = ((gx * 5 + gy * 3) % 7 + (gx ^ gy) % 4) % 5
        base_h = 12.0 + level * 14.0
        max_lift = 10.0 + level * 4.5
        delay = (gx * 0.16 + gy * 0.22) % 3.2
        # Center grid around (600, 240)
        bars.append(build_3d_bar(gx - cols // 2, gy - rows // 2, base_h, max_lift, delay, palettes[level]))

    bars_block = "\n".join(bars)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img" aria-label="SOUL-2013 3D Animated Contribution Skyline">
  <defs>
    <linearGradient id="c3dBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020611"/>
      <stop offset="50%" stop-color="#06112B"/>
      <stop offset="100%" stop-color="#0A1A3E"/>
    </linearGradient>
    <radialGradient id="c3dGlow" cx="50%" cy="60%" r="50%">
      <stop offset="0%" stop-color="#00F0FF" stop-opacity="0.28"/>
      <stop offset="60%" stop-color="#1E6BFF" stop-opacity="0.1"/>
      <stop offset="100%" stop-color="#020611" stop-opacity="0"/>
    </radialGradient>
    <pattern id="c3dGrid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#1E3A8A" stroke-width="0.5" stroke-opacity="0.25"/>
    </pattern>
  </defs>

  <rect x="6" y="6" width="1188" height="408" rx="16" fill="url(#c3dBg)" stroke="#1E40AF" stroke-width="1.5"/>
  <rect x="6" y="6" width="1188" height="408" rx="16" fill="url(#c3dGrid)"/>
  <ellipse cx="600" cy="245" rx="430" ry="150" fill="url(#c3dGlow)"/>

  <!-- Header -->
  <text x="36" y="44" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="14" font-weight="700" letter-spacing="1.5">
    3D CONTRIBUTION SKYLINE // ANIMATED COMMIT MATRIX
  </text>
  <text x="1164" y="44" text-anchor="end" fill="#7DD3FC" font-family="'JetBrains Mono', monospace" font-size="12">
    USER: @SOUL-2013
  </text>

  <!-- Isometric Base Platform -->
  <polygon points="600,115 920,275 600,385 280,275" fill="#040C20" fill-opacity="0.8" stroke="#1E6BFF" stroke-opacity="0.45" stroke-width="1.2"/>

  <!-- 3D Animated Bars -->
{bars_block}

  <!-- Legend -->
  <g transform="translate(36, 376)">
    <text x="0" y="12" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="11">INTENSITY:</text>
    <rect x="82" y="2" width="14" height="12" rx="2" fill="#0F2A5E"/>
    <rect x="102" y="2" width="14" height="12" rx="2" fill="#1D4ED8"/>
    <rect x="122" y="2" width="14" height="12" rx="2" fill="#0284C7"/>
    <rect x="142" y="2" width="14" height="12" rx="2" fill="#38BDF8"/>
    <rect x="162" y="2" width="14" height="12" rx="2" fill="#00F0FF"/>
  </g>
  <text x="1164" y="388" text-anchor="end" fill="#64748B" font-family="'JetBrains Mono', monospace" font-size="11">
    3D ISOMETRIC WAVE SIMULATION • GITHUB-SAFE SMIL ANIMATION
  </text>
</svg>
"""


def generate_3d_contrib(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_3d_contrib_svg().strip() + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "contrib-3d-skyline.svg"
    generate_3d_contrib(out)
    print(f"Generated {out}")
