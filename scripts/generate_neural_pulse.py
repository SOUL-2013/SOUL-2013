"""Generate the floating animated SOUL Neural Core & Dataflow SVG."""

from pathlib import Path


NEURAL_CORE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="SOUL Neural Core and Dataflow">
  <defs>
    <linearGradient id="ncBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020611"/>
      <stop offset="100%" stop-color="#081533"/>
    </linearGradient>
    <radialGradient id="ncGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F0FF" stop-opacity="0.45"/>
      <stop offset="55%" stop-color="#1E6BFF" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="#020611" stop-opacity="0"/>
    </radialGradient>
    <filter id="ncBlur" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <rect x="6" y="6" width="1188" height="308" rx="16" fill="url(#ncBg)" stroke="#1E40AF" stroke-width="1.5"/>
  <circle cx="600" cy="160" r="180" fill="url(#ncGlow)"/>

  <text x="36" y="40" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="13.5" font-weight="700" letter-spacing="1.4">
    SOUL.ORBIT // NEURAL DATAFLOW ARCHITECTURE
  </text>

  <!-- Curved Dataflow Paths -->
  <path id="p1" d="M 220 96 C 360 96, 440 160, 540 160" fill="none" stroke="#1E6BFF" stroke-width="1.8" stroke-opacity="0.6"/>
  <path id="p2" d="M 220 224 C 360 224, 440 160, 540 160" fill="none" stroke="#38BDF8" stroke-width="1.8" stroke-opacity="0.6"/>
  <path id="p3" d="M 660 160 C 760 160, 840 96, 980 96" fill="none" stroke="#00F0FF" stroke-width="1.8" stroke-opacity="0.6"/>
  <path id="p4" d="M 660 160 C 760 160, 840 224, 980 224" fill="none" stroke="#60A5FA" stroke-width="1.8" stroke-opacity="0.6"/>

  <!-- Animated Data Packets -->
  <circle r="4.5" fill="#00F0FF" filter="url(#ncBlur)">
    <animateMotion dur="2.6s" repeatCount="indefinite" path="M 220 96 C 360 96, 440 160, 540 160"/>
  </circle>
  <circle r="4.5" fill="#38BDF8" filter="url(#ncBlur)">
    <animateMotion dur="3.1s" repeatCount="indefinite" path="M 220 224 C 360 224, 440 160, 540 160"/>
  </circle>
  <circle r="4.5" fill="#00F0FF" filter="url(#ncBlur)">
    <animateMotion dur="2.4s" repeatCount="indefinite" path="M 660 160 C 760 160, 840 96, 980 96"/>
  </circle>
  <circle r="4.5" fill="#60A5FA" filter="url(#ncBlur)">
    <animateMotion dur="2.9s" repeatCount="indefinite" path="M 660 160 C 760 160, 840 224, 980 224"/>
  </circle>

  <!-- Floating Left Nodes -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-6; 0,0" dur="3.6s" repeatCount="indefinite"/>
    <rect x="60" y="68" width="160" height="56" rx="10" fill="#081430" stroke="#1E6BFF" stroke-width="1.4"/>
    <text x="140" y="93" text-anchor="middle" fill="#F8FAFC" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700">WEB CREATOR</text>
    <text x="140" y="112" text-anchor="middle" fill="#38BDF8" font-family="'Segoe UI', sans-serif" font-size="11">UI / Frontend Systems</text>
  </g>

  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,6; 0,0" dur="4.0s" repeatCount="indefinite"/>
    <rect x="60" y="196" width="160" height="56" rx="10" fill="#081430" stroke="#38BDF8" stroke-width="1.4"/>
    <text x="140" y="221" text-anchor="middle" fill="#F8FAFC" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700">AI &amp; LOGIC</text>
    <text x="140" y="240" text-anchor="middle" fill="#93C5FD" font-family="'Segoe UI', sans-serif" font-size="11">Automation &amp; Concepts</text>
  </g>

  <!-- Center Floating Core -->
  <g transform="translate(600, 160)">
    <circle r="66" fill="#06122B" stroke="#00F0FF" stroke-width="2" filter="url(#ncBlur)"/>
    <circle r="54" fill="none" stroke="#1E6BFF" stroke-width="1.4" stroke-dasharray="10 6">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/>
    </circle>
    <circle r="40" fill="none" stroke="#38BDF8" stroke-width="1.2" stroke-dasharray="4 6">
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="10s" repeatCount="indefinite"/>
    </circle>
    <text x="0" y="-2" text-anchor="middle" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="18" font-weight="800" letter-spacing="2">SOUL</text>
    <text x="0" y="16" text-anchor="middle" fill="#CBD5E1" font-family="'JetBrains Mono', monospace" font-size="9.5">CORE ENGINE</text>
  </g>

  <!-- Floating Right Nodes -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,6; 0,0" dur="3.8s" repeatCount="indefinite"/>
    <rect x="980" y="68" width="160" height="56" rx="10" fill="#081430" stroke="#00F0FF" stroke-width="1.4"/>
    <text x="1060" y="93" text-anchor="middle" fill="#F8FAFC" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700">SOFTWARE DEV</text>
    <text x="1060" y="112" text-anchor="middle" fill="#7DD3FC" font-family="'Segoe UI', sans-serif" font-size="11">XERQON &amp; Tools</text>
  </g>

  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-6; 0,0" dur="4.2s" repeatCount="indefinite"/>
    <rect x="980" y="196" width="160" height="56" rx="10" fill="#081430" stroke="#60A5FA" stroke-width="1.4"/>
    <text x="1060" y="221" text-anchor="middle" fill="#F8FAFC" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700">GAME WORLDS</text>
    <text x="1060" y="240" text-anchor="middle" fill="#93C5FD" font-family="'Segoe UI', sans-serif" font-size="11">Openworld &amp; FARM</text>
  </g>
</svg>
"""


def generate_neural_core(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(NEURAL_CORE_SVG.strip() + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "neural-core.svg"
    generate_neural_core(out)
    print(f"Generated {out}")
