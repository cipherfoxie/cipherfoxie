#!/usr/bin/env python3
"""Build the sovgrid GitHub-profile banner as a self-contained SVG.

Design: dark "datacenter at home" terminal aesthetic.
- Background  #0d1117  (matches GitHub dark + sovgrid blog)
- Accent      #76b900  (NVIDIA green, the blog's --accent)
- Display     JetBrains Mono (engineering/terminal character)
- Body        Inter (brand body font)
Fonts are embedded base64 so the SVG renders identically everywhere.
"""
from pathlib import Path

HERE = Path(__file__).parent
jbm = (HERE / "assets" / "jbm.b64").read_text().strip()
inter = (HERE / "assets" / "inter.b64").read_text().strip()

W, H = 1280, 400

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-kerning="normal">
  <defs>
    <style>
      @font-face {{ font-family:'JBM'; src:url(data:font/woff2;base64,{jbm}) format('woff2'); font-weight:100 900; }}
      @font-face {{ font-family:'InterV'; src:url(data:font/woff2;base64,{inter}) format('woff2'); font-weight:100 900; }}
      .mono {{ font-family:'JBM','JetBrains Mono',monospace; }}
      .sans {{ font-family:'InterV','Inter',sans-serif; }}
    </style>
    <radialGradient id="glow" cx="26%" cy="42%" r="62%">
      <stop offset="0%" stop-color="#76b900" stop-opacity="0.20"/>
      <stop offset="55%" stop-color="#76b900" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#76b900" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0d1117"/>
      <stop offset="100%" stop-color="#0a0d13"/>
    </linearGradient>
    <linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#76b900" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#76b900" stop-opacity="0"/>
    </linearGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.2" fill="#9fb0c8" fill-opacity="0.05"/>
    </pattern>
    <filter id="grain">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch" result="n"/>
      <feColorMatrix in="n" type="saturate" values="0"/>
      <feComponentTransfer><feFuncA type="linear" slope="0.05"/></feComponentTransfer>
      <feComposite operator="over" in2="SourceGraphic"/>
    </filter>
    <clipPath id="frame"><rect x="0" y="0" width="{W}" height="{H}" rx="0"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect width="{W}" height="{H}" fill="url(#glow)"/>

    <!-- top bar: live dot + origin -->
    <circle cx="84" cy="62" r="6" fill="#76b900"/>
    <circle cx="84" cy="62" r="11" fill="none" stroke="#76b900" stroke-opacity="0.35" stroke-width="1.5"/>
    <text x="104" y="68" class="mono" font-size="18" font-weight="600" fill="#e6edf3">sovgrid.org</text>
    <text x="218" y="68" class="mono" font-size="18" font-weight="500" fill="#586677">// engineering log</text>

    <!-- headline -->
    <text x="80" y="172" class="mono" font-size="44" font-weight="800" fill="#f2f6f0" letter-spacing="-0.5">Running AI at home.</text>
    <text x="80" y="228" class="mono" font-size="44" font-weight="800" letter-spacing="-0.5"><tspan fill="#76b900">No cloud. No compromises.</tspan><tspan fill="#d2f4a0">&#8202;&#9613;</tspan></text>

    <!-- subline -->
    <text x="82" y="276" class="sans" font-size="19" font-weight="500" fill="#d4dae4">Self-hosted LLMs on NVIDIA DGX Spark <tspan fill="#586677">&#183;</tspan> real errors, real fixes.</text>

    <!-- divider -->
    <rect x="82" y="304" width="600" height="2" fill="url(#rule)"/>

    <!-- footer links -->
    <text x="82" y="342" class="mono" font-size="16" font-weight="500" fill="#8b95a5">sovgrid.org<tspan fill="#3a4452">&#160;&#160;&#160;&#183;&#160;&#160;&#160;</tspan>nostr: cipherfox@sovgrid.org<tspan fill="#3a4452">&#160;&#160;&#160;&#183;&#160;&#160;&#160;</tspan>RSS sovgrid.org/rss.xml</text>

    <!-- right terminal card -->
    <g>
      <rect x="824" y="92" width="376" height="216" rx="12" fill="#11151c" stroke="#76b900" stroke-opacity="0.28" stroke-width="1.5"/>
      <circle cx="848" cy="118" r="5" fill="#ff5f56"/>
      <circle cx="868" cy="118" r="5" fill="#ffbd2e"/>
      <circle cx="888" cy="118" r="5" fill="#76b900"/>
      <text x="912" y="123" class="mono" font-size="13" font-weight="500" fill="#586677">cipherfox@dgx-spark:~</text>
      <line x1="824" y1="140" x2="1200" y2="140" stroke="#ffffff" stroke-opacity="0.06" stroke-width="1"/>
      <text x="848" y="174" class="mono" font-size="15.5" font-weight="600"><tspan fill="#76b900">$</tspan><tspan fill="#e6edf3"> docker compose up -d</tspan></text>
      <text x="848" y="202" class="mono" font-size="15.5" font-weight="500"><tspan fill="#76b900">&#10003;</tspan><tspan fill="#c9d3e0"> sglang</tspan><tspan fill="#3a4452">&#160;&#160;&#160;&#160;</tspan><tspan fill="#76b900">&#10003;</tspan><tspan fill="#c9d3e0"> open-webui</tspan></text>
      <text x="848" y="228" class="mono" font-size="15.5" font-weight="500"><tspan fill="#76b900">&#10003;</tspan><tspan fill="#c9d3e0"> caddy</tspan><tspan fill="#3a4452">&#160;&#160;&#160;&#160;&#160;</tspan><tspan fill="#76b900">&#10003;</tspan><tspan fill="#c9d3e0"> comfyui</tspan></text>
      <text x="848" y="262" class="mono" font-size="15.5" font-weight="600"><tspan fill="#76b900">$</tspan><tspan fill="#d2f4a0">&#160;&#9613;</tspan></text>
      <text x="848" y="290" class="mono" font-size="12.5" font-weight="500" fill="#586677">4 services up &#183; 0 cloud calls</text>
    </g>

    <rect width="{W}" height="{H}" filter="url(#grain)" opacity="0.5"/>
    <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="none" stroke="#76b900" stroke-opacity="0.10" stroke-width="1"/>
  </g>
</svg>'''

(HERE / "assets" / "banner.svg").write_text(svg)

# HTML wrapper for a crisp headless-chromium screenshot
html = ('<!doctype html><html><head><meta charset="utf-8">'
        '<style>html,body{margin:0;padding:0;background:#0d1117}'
        f'svg{{display:block;width:{W}px;height:{H}px}}</style></head><body>'
        + svg + '</body></html>')
(HERE / "render.html").write_text(html)
print("wrote assets/banner.svg + render.html")

# Render to PNG (2x for retina):
#   chromium --headless --no-sandbox --hide-scrollbars --force-device-scale-factor=2 \
#     --window-size=1280,400 --default-background-color=00000000 \
#     --screenshot=assets/banner.png "file://$PWD/render.html"
