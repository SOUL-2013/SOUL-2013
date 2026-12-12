"""Generate animated cybernetic section divider SVGs."""

from pathlib import Path


DIVIDER_PULSE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 44" width="1200" height="44" role="img" aria-label="Animated section divider">
  <defs>
    <linearGradient id="pulseLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#030712" stop-opacity="0"/>
      <stop offset="20%" stop-color="#1E6BFF" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="#00F0FF" stop-opacity="1"/>
      <stop offset="80%" stop-color="#1E6BFF" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#030712" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="pulseDot" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00F0FF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00F0FF" stop-opacity="1"/>
      <stop offset="100%" stop-color="#00F0FF" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <line x1="40" y1="22" x2="1160" y2="22" stroke="url(#pulseLine)" stroke-width="1.5"/>

  <!-- Animated energy packet -->
  <rect x="-120" y="20.5" width="120" height="3" rx="1.5" fill="url(#pulseDot)">
    <animate attributeName="x" values="-120;1200" dur="3.6s" repeatCount="indefinite"/>
  </rect>

  <!-- Center Diamond Node -->
  <g transform="translate(600, 22)">
    <polygon points="0,-10 10,0 0,10 -10,0" fill="#071026" stroke="#00F0FF" stroke-width="1.8"/>
    <circle r="3.5" fill="#00F0FF">
      <animate attributeName="r" values="2.5;4.5;2.5" dur="2.2s" repeatCount="indefinite"/>
    </circle>
  </g>

  <!-- Side Nodes -->
  <circle cx="300" cy="22" r="3" fill="#1E6BFF"/>
  <circle cx="900" cy="22" r="3" fill="#1E6BFF"/>
</svg>
"""


DIVIDER_WAVE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 56" width="1200" height="56" role="img" aria-label="Animated wave divider">
  <defs>
    <linearGradient id="waveStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#071026" stop-opacity="0"/>
      <stop offset="25%" stop-color="#1E6BFF" stop-opacity="0.85"/>
      <stop offset="50%" stop-color="#00F0FF" stop-opacity="1"/>
      <stop offset="75%" stop-color="#1E6BFF" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#071026" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="waveClip">
      <rect x="0" y="0" width="1200" height="56"/>
    </clipPath>
  </defs>

  <g clip-path="url(#waveClip)">
    <path d="M -200 28 Q -100 10 0 28 T 200 28 T 400 28 T 600 28 T 800 28 T 1000 28 T 1200 28 T 1400 28"
          fill="none" stroke="url(#waveStroke)" stroke-width="2">
      <animateTransform attributeName="transform" type="translate" from="0 0" to="200 0" dur="4.5s" repeatCount="indefinite"/>
    </path>
    <path d="M -200 28 Q -100 46 0 28 T 200 28 T 400 28 T 600 28 T 800 28 T 1000 28 T 1200 28 T 1400 28"
          fill="none" stroke="#1E6BFF" stroke-opacity="0.45" stroke-width="1.4">
      <animateTransform attributeName="transform" type="translate" from="200 0" to="0 0" dur="6s" repeatCount="indefinite"/>
    </path>
  </g>
</svg>
"""


def generate_dividers(assets_dir: Path) -> list[Path]:
    assets_dir.mkdir(parents=True, exist_ok=True)
    pulse_path = assets_dir / "divider-pulse.svg"
    wave_path = assets_dir / "divider-wave.svg"
    pulse_path.write_text(DIVIDER_PULSE_SVG.strip() + "\n", encoding="utf-8")
    wave_path.write_text(DIVIDER_WAVE_SVG.strip() + "\n", encoding="utf-8")
    return [pulse_path, wave_path]


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    for p in generate_dividers(out_dir):
        print(f"Generated {p}")
