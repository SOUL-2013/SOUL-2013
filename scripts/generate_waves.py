"""Generate the max-level animated futuristic wave footer SVG."""

from pathlib import Path


FOOTER_WAVE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 200" width="1200" height="200" role="img" aria-label="SOUL-2013 Animated Footer">
  <defs>
    <linearGradient id="footerBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020611"/>
      <stop offset="100%" stop-color="#08142F"/>
    </linearGradient>
    <linearGradient id="wave1Grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0F2A6B" stop-opacity="0.6"/>
      <stop offset="50%" stop-color="#1E6BFF" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#00F0FF" stop-opacity="0.4"/>
    </linearGradient>
    <linearGradient id="wave2Grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00F0FF" stop-opacity="0.3"/>
      <stop offset="50%" stop-color="#1E6BFF" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#0A1D4A" stop-opacity="0.65"/>
    </linearGradient>
    <clipPath id="footerClip">
      <rect x="6" y="6" width="1188" height="188" rx="16"/>
    </clipPath>
  </defs>

  <rect x="6" y="6" width="1188" height="188" rx="16" fill="url(#footerBg)" stroke="#1E40AF" stroke-width="1.5"/>

  <g clip-path="url(#footerClip)">
    <!-- Back Animated Wave -->
    <path d="M -300 108 C -150 64, 0 152, 150 108 C 300 64, 450 152, 600 108 C 750 64, 900 152, 1050 108 C 1200 64, 1350 152, 1500 108 L 1500 200 L -300 200 Z"
          fill="url(#wave1Grad)">
      <animateTransform attributeName="transform" type="translate" from="0 0" to="300 0" dur="10s" repeatCount="indefinite"/>
    </path>

    <!-- Front Animated Wave -->
    <path d="M -300 130 C -150 164, 0 96, 150 130 C 300 164, 450 96, 600 130 C 750 164, 900 96, 1050 130 C 1200 164, 1350 96, 1500 130 L 1500 200 L -300 200 Z"
          fill="url(#wave2Grad)">
      <animateTransform attributeName="transform" type="translate" from="300 0" to="0 0" dur="7.5s" repeatCount="indefinite"/>
    </path>

    <!-- Glowing Floating Particles -->
    <circle cx="220" cy="60" r="2" fill="#00F0FF">
      <animate attributeName="opacity" values="0.2;1;0.2" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="980" cy="60" r="2" fill="#38BDF8">
      <animate attributeName="opacity" values="1;0.2;1" dur="2.6s" repeatCount="indefinite"/>
    </circle>

    <!-- Center Typography -->
    <text x="600" y="64" text-anchor="middle" fill="#F8FAFC" font-family="'Segoe UI', 'Inter', sans-serif" font-size="23" font-weight="800" letter-spacing="1.8">
      SOUMADIP ORBIT UNIVERSAL LABS
    </text>
    <text x="600" y="92" text-anchor="middle" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="14" letter-spacing="0.8">
      "Where ideas meet advanced ecosystem."
    </text>
    <text x="600" y="160" text-anchor="middle" fill="#BAE6FD" font-family="'JetBrains Mono', monospace" font-size="12">
      Crafted by Soumadip Biswas (@SOUL-2013) • Star the repo if you like the SOUL vision!
    </text>
  </g>
</svg>
"""


def generate_footer_wave(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(FOOTER_WAVE_SVG.strip() + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "footer-wave.svg"
    generate_footer_wave(out)
    print(f"Generated {out}")
