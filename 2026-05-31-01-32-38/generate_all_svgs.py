import os, re, json

OUT = r'C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\img'
os.makedirs(OUT, exist_ok=True)
HTML = r'C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\index.html'

# ============================================================
# Generate high-quality product SVGs (400x400, e-commerce style)
# ============================================================

def save_svg(name, content):
    path = os.path.join(OUT, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'  OK: {name}')

# ---- 1. Plush toy (classic Kitty face, white body) ----
save_svg('prod-classic.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#ffd6e5"/>
  </radialGradient>
  <radialGradient id="face" cx="50%" cy="42%" r="52%">
    <stop offset="0%" stop-color="#ffffff"/>
    <stop offset="100%" stop-color="#fff0f7"/>
  </radialGradient>
</defs>
<rect fill="url(#bg)" width="400" height="400" rx="20"/>
<!-- shadow -->
<ellipse cx="200" cy="362" rx="90" ry="14" fill="#f8bbd9" opacity="0.35"/>
<!-- body -->
<ellipse cx="200" cy="290" rx="100" ry="78" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<!-- dress sash -->
<path d="M168 262 Q200 244 232 262" stroke="#ff6b9d" stroke-width="5" fill="none" stroke-linecap="round"/>
<circle cx="200" cy="256" r="8" fill="#ff3d7f"/>
<!-- left arm -->
<path d="M110 272 Q78 250 86 226" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<!-- right arm -->
<path d="M290 272 Q322 250 314 226" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<!-- left leg -->
<ellipse cx="164" cy="356" rx="34" ry="24" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<!-- right leg -->
<ellipse cx="236" cy="356" rx="34" ry="24" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<!-- head -->
<ellipse cx="200" cy="175" rx="108" ry="98" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<!-- left ear -->
<ellipse cx="118" cy="86" rx="34" ry="40" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="86" rx="17" ry="22" fill="#ffb3d1"/>
<!-- right ear -->
<ellipse cx="282" cy="86" rx="34" ry="40" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="86" rx="17" ry="22" fill="#ffb3d1"/>
<!-- left eye -->
<ellipse cx="170" cy="168" rx="15" ry="17" fill="#1a1a1a"/>
<ellipse cx="175" cy="162" rx="5.5" ry="6.5" fill="white"/>
<!-- right eye -->
<ellipse cx="230" cy="168" rx="15" ry="17" fill="#1a1a1a"/>
<ellipse cx="235" cy="162" rx="5.5" ry="6.5" fill="white"/>
<!-- nose -->
<ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
<!-- mouth -->
<path d="M182 202 Q200 218 218 202" stroke="#ff6b9d" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<!-- whiskers left -->
<line x1="52" y1="184" x2="162" y2="190" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
<line x1="52" y1="200" x2="162" y2="200" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
<!-- whiskers right -->
<line x1="238" y1="190" x2="348" y2="184" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
<line x1="238" y1="200" x2="348" y2="200" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
<!-- big red bow on head -->
<path d="M222 108 L272 76 L260 112 L272 148 L222 124 Z" fill="#ff3d7f" stroke="#ff1744" stroke-width="2.5"/>
<path d="M222 108 L172 76 L184 112 L172 148 L222 124 Z" fill="#ff1744" stroke="#ff3d7f" stroke-width="2.5"/>
<circle cx="222" cy="108" r="14" fill="#ff3d7f" stroke="#ff1744" stroke-width="2"/>
<!-- label -->
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#c0417a">Hello Kitty Classic Plush 30cm</text>
</svg>''')

# ---- 2. Pajama Kitty ----
save_svg('prod-pajama.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg2" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#ffb3d1"/>
  </radialGradient>
</defs>
<rect fill="url(#bg2)" width="400" height="400" rx="20"/>
<ellipse cx="200" cy="362" rx="90" ry="14" fill="#f48fb1" opacity="0.3"/>
<!-- pajama body -->
<ellipse cx="200" cy="292" rx="102" ry="80" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- stars on pajama -->
<text x="164" y="288" font-size="30" fill="#ff3d7f" font-family="Arial">*</text>
<text x="210" y="304" font-size="22" fill="#ff1744">*</text>
<text x="182" y="272" font-size="18" fill="#ff3d7f">*</text>
<text x="238" y="280" font-size="15" fill="#ff6b9d">*</text>
<!-- sleep cap -->
<path d="M120 142 Q200 22 280 132" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<circle cx="280" cy="132" r="16" fill="white" stroke="#ff6b9d" stroke-width="2"/>
<!-- Zzz -->
<text x="296" y="118" font-size="36" fill="#ff6b9d" font-family="Arial" font-weight="bold" opacity="0.55">z</text>
<text x="318" y="92" font-size="26" fill="#ffb3d1" font-family="Arial" font-weight="bold" opacity="0.5">z</text>
<!-- head -->
<ellipse cx="200" cy="175" rx="108" ry="98" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- ears -->
<ellipse cx="118" cy="86" rx="34" ry="40" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="86" rx="17" ry="22" fill="#ffb3d1"/>
<ellipse cx="282" cy="86" rx="34" ry="40" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="86" rx="17" ry="22" fill="#ffb3d1"/>
<!-- sleepy eyes -->
<path d="M148 166 Q172 146 196 166" stroke="#1a1a1a" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M204 166 Q228 146 252 166" stroke="#1a1a1a" stroke-width="8" fill="none" stroke-linecap="round"/>
<!-- nose -->
<ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
<!-- small bow -->
<path d="M216 126 L244 106 L234 130 L244 154 L216 134 Z" fill="#ff3d7f"/>
<path d="M216 126 L188 106 L198 130 L188 154 L216 134 Z" fill="#ff1744"/>
<circle cx="216" cy="126" r="8" fill="#ff3d7f"/>
<!-- arms -->
<path d="M110 274 Q76 252 84 230" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M290 274 Q324 252 316 230" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#c0417a">Hello Kitty Pajama 45cm</text>
</svg>''')

# ---- 3. Christmas Kitty ----
save_svg('prod-xmas.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg3" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#ffebee"/>
    <stop offset="100%" stop-color="#ffcdd2"/>
  </radialGradient>
</defs>
<rect fill="url(#bg3)" width="400" height="400" rx="20"/>
<!-- snowflakes -->
<text x="46" y="48" font-size="22" fill="#90caf9" opacity="0.7">*</text>
<text x="334" y="78" font-size="18" fill="#90caf9" opacity="0.7">*</text>
<text x="76" y="342" font-size="20" fill="#90caf9" opacity="0.7">*</text>
<ellipse cx="200" cy="362" rx="90" ry="14" fill="#ef9a9a" opacity="0.35"/>
<!-- santa body -->
<ellipse cx="200" cy="298" rx="102" ry="80" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
<!-- white fur trim -->
<rect x="106" y="290" width="188" height="22" rx="11" fill="white" stroke="#eee" stroke-width="1"/>
<!-- belt -->
<rect x="160" y="306" width="80" height="14" rx="4" fill="#1a1a1a"/>
<rect x="186" y="302" width="28" height="22" rx="3" fill="#ffd700"/>
<!-- santa hat -->
<path d="M102 150 L200 18 L298 150 Z" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
<rect x="96" y="142" width="208" height="22" rx="11" fill="white"/>
<circle cx="200" cy="36" r="18" fill="white"/>
<!-- head -->
<ellipse cx="200" cy="175" rx="108" ry="98" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- ears -->
<ellipse cx="118" cy="86" rx="34" ry="40" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="86" rx="17" ry="22" fill="#ffb3d1"/>
<ellipse cx="282" cy="86" rx="34" ry="40" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="86" rx="17" ry="22" fill="#ffb3d1"/>
<!-- eyes -->
<ellipse cx="170" cy="168" rx="15" ry="17" fill="#1a1a1a"/>
<ellipse cx="175" cy="162" rx="5.5" ry="6.5" fill="white"/>
<ellipse cx="230" cy="168" rx="15" ry="17" fill="#1a1a1a"/>
<ellipse cx="235" cy="162" rx="5.5" ry="6.5" fill="white"/>
<!-- nose -->
<ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
<!-- gift box -->
<rect x="152" y="268" width="52" height="42" rx="4" fill="#ffd700" stroke="#ffa000" stroke-width="2"/>
<rect x="172" y="268" width="12" height="42" fill="#ff3d7f"/>
<line x1="152" y1="289" x2="204" y2="289" stroke="#ff3d7f" stroke-width="4"/>
<path d="M176 260 L164 274 L176 266 L188 274 Z" fill="#ff3d7f"/>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#b71c1c">Hello Kitty Christmas 25cm</text>
</svg>''')

# ---- 4. Rainbow Kitty (5-piece set) ----
save_svg('prod-rainbow.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg4" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#fff9c4"/>
  </radialGradient>
</defs>
<rect fill="url(#bg4)" width="400" height="400" rx="20"/>
<!-- rainbow arcs -->
<path d="M14 296 Q118 -36 386 296" stroke="#ff0000" stroke-width="16" fill="none" opacity="0.6"/>
<path d="M24 296 Q120 -18 376 296" stroke="#ff8800" stroke-width="16" fill="none" opacity="0.6"/>
<path d="M34 296 Q122 -2 366 296" stroke="#ffff00" stroke-width="16" fill="none" opacity="0.6"/>
<path d="M44 296 Q124 14 356 296" stroke="#00c853" stroke-width="16" fill="none" opacity="0.6"/>
<path d="M54 296 Q126 30 346 296" stroke="#2979ff" stroke-width="16" fill="none" opacity="0.6"/>
<path d="M64 296 Q128 46 336 296" stroke="#aa00ff" stroke-width="16" fill="none" opacity="0.6"/>
<!-- clouds -->
<ellipse cx="58" cy="296" rx="40" ry="22" fill="white" opacity="0.9"/>
<ellipse cx="342" cy="296" rx="40" ry="22" fill="white" opacity="0.9"/>
<!-- 5 small kitties -->
<g transform="translate(58,208) scale(0.44)">
  <ellipse cx="200" cy="175" rx="108" ry="98" fill="white" stroke="#ffb3d1" stroke-width="8"/>
  <ellipse cx="118" cy="86" rx="34" ry="40" fill="white" stroke="#ffb3d1" stroke-width="7"/>
  <ellipse cx="118" cy="86" rx="17" ry="22" fill="#ffb3d1"/>
  <ellipse cx="282" cy="86" rx="34" ry="40" fill="white" stroke="#ffb3d1" stroke-width="7"/>
  <ellipse cx="282" cy="86" rx="17" ry="22" fill="#ffb3d1"/>
  <ellipse cx="170" cy="168" rx="15" ry="17" fill="#1a1a1a"/>
  <ellipse cx="230" cy="168" rx="15" ry="17" fill="#1a1a1a"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
</g>
<g transform="translate(155,208) scale(0.44)">
  <ellipse cx="200" cy="175" rx="108" ry="98" fill="#e3f2fd" stroke="#90caf9" stroke-width="8"/>
  <ellipse cx="282" cy="86" rx="17" ry="22" fill="#90caf9"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#64b5f6"/>
</g>
<g transform="translate(252,208) scale(0.44)">
  <ellipse cx="200" cy="175" rx="108" ry="98" fill="#fffde7" stroke="#fff176" stroke-width="8"/>
  <ellipse cx="282" cy="86" rx="17" ry="22" fill="#fff176"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#fdd835"/>
</g>
<g transform="translate(102,286) scale(0.34)">
  <ellipse cx="200" cy="175" rx="108" ry="98" fill="#f3e5f5" stroke="#ce93d8" stroke-width="8"/>
  <ellipse cx="282" cy="86" rx="17" ry="22" fill="#ce93d8"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ce93d8"/>
</g>
<g transform="translate(228,286) scale(0.34)">
  <ellipse cx="200" cy="175" rx="108" ry="98" fill="#e8f5e9" stroke="#81c784" stroke-width="8"/>
  <ellipse cx="282" cy="86" rx="17" ry="22" fill="#81c784"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#81c784"/>
</g>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Rainbow 5-Piece Set</text>
</svg>''')

# ---- 5. Bow accessory ----
save_svg('prod-bow.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg5" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#fce4ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg5)" width="400" height="400" rx="20"/>
<!-- decorative circles -->
<circle cx="60" cy="60" r="32" fill="#ffb3d1" opacity="0.13"/>
<circle cx="340" cy="78" r="26" fill="#ff6b9d" opacity="0.1"/>
<circle cx="324" cy="338" r="38" fill="#ffb3d1" opacity="0.1"/>
<!-- headband arc -->
<path d="M76 178 Q200 66 324 178" stroke="#ff3d7f" stroke-width="18" fill="none" stroke-linecap="round"/>
<!-- BIG bow on headband -->
<path d="M184 150 L116 88 L134 150 L116 212 L184 178 Z" fill="#ff3d7f" stroke="#ff1744" stroke-width="3"/>
<path d="M184 150 L252 88 L234 150 L252 212 L184 178 Z" fill="#ff1744" stroke="#ff3d7f" stroke-width="3"/>
<circle cx="184" cy="150" r="22" fill="#ff3d7f" stroke="#ff1744" stroke-width="3"/>
<!-- head -->
<ellipse cx="200" cy="238" rx="112" ry="102" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- ears -->
<ellipse cx="118" cy="148" rx="36" ry="44" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="148" rx="18" ry="24" fill="#ffb3d1"/>
<ellipse cx="282" cy="148" rx="36" ry="44" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="148" rx="18" ry="24" fill="#ffb3d1"/>
<!-- eyes -->
<ellipse cx="164" cy="228" rx="16" ry="18" fill="#1a1a1a"/>
<ellipse cx="164" cy="222" rx="5.5" ry="6.5" fill="white"/>
<ellipse cx="236" cy="228" rx="16" ry="18" fill="#1a1a1a"/>
<ellipse cx="236" cy="222" rx="5.5" ry="6.5" fill="white"/>
<!-- nose -->
<ellipse cx="200" cy="252" rx="12" ry="9" fill="#ff6b9d"/>
<!-- blush -->
<ellipse cx="138" cy="250" rx="26" ry="17" fill="#ffb3d1" opacity="0.45"/>
<ellipse cx="262" cy="250" rx="26" ry="17" fill="#ffb3d1" opacity="0.45"/>
<!-- whiskers -->
<line x1="54" y1="238" x2="150" y2="244" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
<line x1="54" y1="258" x2="150" y2="258" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
<line x1="250" y2="244" x2="346" y2="238" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
<line x1="250" y1="258" x2="346" y2="258" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
<!-- sparkles -->
<text x="24" y="130" font-size="32" fill="#ffd700" opacity="0.7">+</text>
<text x="352" y="125" font-size="26" fill="#ff6b9d" opacity="0.6">+</text>
<text x="356" y="308" font-size="22" fill="#ffd700" opacity="0.5">+</text>
<text x="28" y="346" font-size="20" fill="#ff6b9d" opacity="0.5">+</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Bow Headband</text>
</svg>''')

# ---- 6. Necklace ----
save_svg('prod-necklace.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg6" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#f3e5f5"/>
    <stop offset="100%" stop-color="#e8d5f5"/>
  </radialGradient>
</defs>
<rect fill="url(#bg6)" width="400" height="400" rx="20"/>
<!-- pearl strand -->
<path d="M116 296 Q200 264 284 296" stroke="#e8d5f5" stroke-width="4" fill="none" stroke-linecap="round"/>
<!-- pearls -->
<circle cx="124" cy="294" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="148" cy="282" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="172" cy="276" r="11" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<!-- Kitty pendant (center) -->
<circle cx="200" cy="274" r="18" fill="#ff6b9d" stroke="#ff3d7f" stroke-width="2.5"/>
<ellipse cx="194" cy="272" rx="3" ry="3.5" fill="white"/>
<ellipse cx="206" cy="272" rx="3" ry="3.5" fill="white"/>
<ellipse cx="200" cy="278" rx="2.5" ry="1.8" fill="white"/>
<circle cx="196" cy="282" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="220" cy="276" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="244" cy="282" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="268" cy="294" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<!-- chain to pendant -->
<line x1="200" y1="274" x2="200" y2="256" stroke="#d4a8d8" stroke-width="2.5"/>
<!-- head -->
<ellipse cx="200" cy="198" rx="108" ry="98" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- ears -->
<ellipse cx="118" cy="110" rx="34" ry="40" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="110" rx="17" ry="22" fill="#ffb3d1"/>
<ellipse cx="282" cy="110" rx="34" ry="40" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="110" rx="17" ry="22" fill="#ffb3d1"/>
<!-- eyes -->
<ellipse cx="170" cy="190" rx="15" ry="17" fill="#1a1a1a"/>
<ellipse cx="175" cy="184" rx="5.5" ry="6.5" fill="white"/>
<ellipse cx="230" cy="190" rx="15" ry="17" fill="#1a1a1a"/>
<ellipse cx="235" cy="184" rx="5.5" ry="6.5" fill="white"/>
<!-- nose -->
<ellipse cx="200" cy="214" rx="11" ry="8" fill="#ff6b9d"/>
<!-- cheeks -->
<ellipse cx="138" cy="212" rx="26" ry="17" fill="#ffb3d1" opacity="0.4"/>
<ellipse cx="262" cy="212" rx="26" ry="17" fill="#ffb3d1" opacity="0.4"/>
<!-- lavender bow -->
<path d="M218 126 L260 98 L248 130 L260 162 L218 142 Z" fill="#e8d5f5" stroke="#ce93d8" stroke-width="2.5"/>
<path d="M218 126 L176 98 L188 130 L176 162 L218 142 Z" fill="#c8a8e0" stroke="#ce93d8" stroke-width="2.5"/>
<circle cx="218" cy="126" r="12" fill="#e8d5f5" stroke="#ce93d8" stroke-width="2.5"/>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Pearl Necklace</text>
</svg>''')

# ---- 7. Bracelet 3-pack ----
save_svg('prod-bracelet.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg7" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#e8d5f5"/>
    <stop offset="100%" stop-color="#fce4ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg7)" width="400" height="400" rx="20"/>
<!-- bracelet 1 - pink -->
<circle cx="200" cy="155" r="72" fill="none" stroke="#ffb3d1" stroke-width="20" stroke-linecap="round"/>
<circle cx="200" cy="155" r="72" fill="none" stroke="#ff6b9d" stroke-width="7" stroke-dasharray="10 20" opacity="0.5"/>
<!-- charm 1 -->
<circle cx="272" cy="155" r="16" fill="#ff6b9d" stroke="#ff3d7f" stroke-width="2.5"/>
<ellipse cx="267" cy="152" rx="2.5" ry="3" fill="white"/>
<ellipse cx="277" cy="152" rx="2.5" ry="3" fill="white"/>
<ellipse cx="272" cy="156" rx="2.5" ry="1.8" fill="white"/>
<!-- bracelet 2 - purple -->
<circle cx="200" cy="273" r="72" fill="none" stroke="#e8d5f5" stroke-width="20" stroke-linecap="round"/>
<circle cx="200" cy="273" r="72" fill="none" stroke="#ce93d8" stroke-width="7" stroke-dasharray="10 20" opacity="0.5"/>
<!-- charm 2 -->
<circle cx="272" cy="273" r="16" fill="#ce93d8" stroke="#ab47bc" stroke-width="2.5"/>
<ellipse cx="267" cy="270" rx="2.5" ry="3" fill="white"/>
<ellipse cx="277" cy="270" rx="2.5" ry="3" fill="white"/>
<ellipse cx="272" cy="274" rx="2.5" ry="1.8" fill="white"/>
<!-- bracelet 3 - blue -->
<circle cx="200" cy="391" r="72" fill="none" stroke="#b8e8ff" stroke-width="20" stroke-linecap="round"/>
<circle cx="200" cy="9" r="72" fill="none" stroke="#64b5f6" stroke-width="7" stroke-dasharray="10 20" opacity="0.5" transform="rotate(180 200 9)"/>
<!-- charm 3 (top) -->
<circle cx="272" cy="9" r="16" fill="#64b5f6" stroke="#42a5f5" stroke-width="2.5"/>
<ellipse cx="267" cy="12" rx="2.5" ry="3" fill="white"/>
<ellipse cx="277" cy="12" rx="2.5" ry="3" fill="white"/>
<ellipse cx="272" cy="8" rx="2.5" ry="1.8" fill="white"/>
<!-- sparkles -->
<text x="38" y="58" font-size="22" fill="#ffd700" opacity="0.6">+</text>
<text x="338" y="56" font-size="18" fill="#ff6b9d" opacity="0.5">+</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Bracelet 3-Pack</text>
</svg>''')

# ---- 8. Earring set ----
save_svg('prod-earring.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg8" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff8e1"/>
    <stop offset="100%" stop-color="#ffecb3"/>
  </radialGradient>
</defs>
<rect fill="url(#bg8)" width="400" height="400" rx="20"/>
<!-- 6 earring pairs displayed as a grid -->
<!-- Row 1 - pair 1 (pink) -->
<circle cx="120" cy="80" r="28" fill="none" stroke="#ffb3d1" stroke-width="5"/>
<circle cx="120" cy="80" r="8" fill="#ff6b9d"/>
<circle cx="280" cy="80" r="28" fill="none" stroke="#ffb3d1" stroke-width="5"/>
<circle cx="280" cy="80" r="8" fill="#ff6b9d"/>
<!-- Row 1 - pair 2 (purple) -->
<circle cx="120" cy="160" r="28" fill="none" stroke="#e8d5f5" stroke-width="5"/>
<circle cx="120" cy="160" r="8" fill="#ce93d8"/>
<circle cx="280" cy="160" r="28" fill="none" stroke="#e8d5f5" stroke-width="5"/>
<circle cx="280" cy="160" r="8" fill="#ce93d8"/>
<!-- Row 2 - pair 3 (gold) -->
<circle cx="120" cy="240" r="28" fill="none" stroke="#fff9c4" stroke-width="5"/>
<circle cx="120" cy="240" r="8" fill="#ffd700"/>
<circle cx="280" cy="240" r="28" fill="none" stroke="#fff9c4" stroke-width="5"/>
<circle cx="280" cy="240" r="8" fill="#ffd700"/>
<!-- Row 3 - pair 4 (blue) -->
<circle cx="120" cy="320" r="28" fill="none" stroke="#b8e8ff" stroke-width="5"/>
<circle cx="120" cy="320" r="8" fill="#64b5f6"/>
<circle cx="280" cy="320" r="28" fill="none" stroke="#b8e8ff" stroke-width="5"/>
<circle cx="280" cy="320" r="8" fill="#64b5f6"/>
<!-- Kitty face next to each pair (small) -->
<ellipse cx="200" cy="76" rx="18" ry="16" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<ellipse cx="200" cy="76" rx="18" ry="16" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Earring 6-Pair Set</text>
</svg>''')

# ---- 9. Notebook ----
save_svg('prod-notebook.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg9" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#e8d5f5"/>
  </radialGradient>
</defs>
<rect fill="url(#bg9)" width="400" height="400" rx="20"/>
<!-- notebook body -->
<rect x="100" y="90" width="200" height="260" rx="12" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- notebook cover design -->
<rect x="100" y="90" width="200" height="80" rx="12 12 0 0" fill="#ff3d7f"/>
<rect x="100" y="90" width="200" height="80" rx="12 12 0 0" fill="#ff3d7f" opacity="0.85"/>
<!-- Kitty face on cover -->
<ellipse cx="200" cy="118" rx="38" ry="34" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="186" cy="112" rx="5" ry="6" fill="#1a1a1a"/>
<ellipse cx="214" cy="112" rx="5" ry="6" fill="#1a1a1a"/>
<ellipse cx="200" cy="122" rx="4" ry="3" fill="#ff6b9d"/>
<!-- bow on cover -->
<path d="M212 98 L230 86 L226 100 L230 114 L212 104 Z" fill="#ffd700"/>
<path d="M212 98 L194 86 L198 100 L194 114 L212 104 Z" fill="#ffc400"/>
<circle cx="212" cy="98" r="5" fill="#ffd700"/>
<!-- spiral binding -->
<line x1="100" y1="170" x2="300" y2="170" stroke="#ffb3d1" stroke-width="1" opacity="0.5"/>
<line x1="100" y1="190" x2="300" y2="190" stroke="#ffb3d1" stroke-width="1" opacity="0.5"/>
<line x1="100" y1="210" x2="300" y2="210" stroke="#ffb3d1" stroke-width="1" opacity="0.5"/>
<line x1="100" y1="230" x2="300" y2="230" stroke="#ffb3d1" stroke-width="1" opacity="0.5"/>
<line x1="100" y1="250" x2="300" y2="250" stroke="#ffb3d1" stroke-width="1" opacity="0.5"/>
<line x1="100" y1="270" x2="300" y2="270" stroke="#ffb3d1" stroke-width="1" opacity="0.5"/>
<line x1="100" y1="290" x2="300" y2="290" stroke="#ffb3d1" stroke-width="1" opacity="0.5"/>
<!-- Kitty mini face repeated at bottom -->
<ellipse cx="200" cy="330" rx="30" ry="26" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<ellipse cx="190" cy="326" rx="4" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="210" cy="326" rx="4" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="332" rx="3" ry="2.2" fill="#ff6b9d"/>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Notebook A5</text>
</svg>''')

# ---- 10. Pencil case ----
save_svg('prod-pencilcase.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg10" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#ffb3d1"/>
  </radialGradient>
</defs>
<rect fill="url(#bg10)" width="400" height="400" rx="20"/>
<!-- pencil case body -->
<rect x="90" y="130" width="220" height="140" rx="18" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- pencil case flap -->
<path d="M90 148 Q200 100 310 148" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="3"/>
<!-- Kitty face on flap -->
<ellipse cx="200" cy="138" rx="36" ry="32" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="187" cy="134" rx="4.5" ry="5" fill="#1a1a1a"/>
<ellipse cx="213" cy="134" rx="4.5" ry="5" fill="#1a1a1a"/>
<ellipse cx="200" cy="142" rx="3.5" ry="2.5" fill="#ff6b9d"/>
<!-- mini bow -->
<path d="M210 126 L222 118 L218 128 L222 138 L210 132 Z" fill="#ff3d7f"/>
<path d="M210 126 L198 118 L202 128 L198 138 L210 132 Z" fill="#ff1744"/>
<circle cx="210" cy="126" r="5" fill="#ff3d7f"/>
<!-- pens peeking out -->
<rect x="130" y="168" width="8" height="80" rx="3" fill="#ff6b9d" transform="rotate(-8 134 208)"/>
<rect x="160" y="164" width="8" height="84" rx="3" fill="#64b5f6" transform="rotate(3 164 206)"/>
<rect x="190" y="166" width="8" height="82" rx="3" fill="#ffd700" transform="rotate(-2 194 207)"/>
<rect x="220" y="168" width="8" height="80" rx="3" fill="#81c784" transform="rotate(5 224 208)"/>
<rect x="250" y="166" width="8" height="82" rx="3" fill="#ce93d8" transform="rotate(-4 254 207)"/>
<!-- 10pcs label -->
<rect x="140" y="320" width="120" height="32" rx="16" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="342" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="white" font-weight="bold">10 PCS</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Pencil Case Set</text>
</svg>''')

# ---- 11. Highlighter ----
save_svg('prod-highlighter.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg11" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fffde7"/>
    <stop offset="100%" stop-color="#fff9c4"/>
  </radialGradient>
</defs>
<rect fill="url(#bg11)" width="400" height="400" rx="20"/>
<!-- 8 highlighters arranged nicely -->
<g transform="translate(80,100)">
  <!-- pen bodies -->
  <rect x="0" y="0" width="28" height="160" rx="8" fill="#ff6b9d" stroke="#ff3d7f" stroke-width="2"/>
  <rect x="44" y="0" width="28" height="160" rx="8" fill="#ffd700" stroke="#ffa000" stroke-width="2"/>
  <rect x="88" y="0" width="28" height="160" rx="8" fill="#64b5f6" stroke="#2979ff" stroke-width="2"/>
  <rect x="132" y="0" width="28" height="160" rx="8" fill="#81c784" stroke="#388e3c" stroke-width="2"/>
  <rect x="176" y="0" width="28" height="160" rx="8" fill="#ce93d8" stroke="#8e24aa" stroke-width="2"/>
  <rect x="16" y="20" width="0" height="0" rx="0" fill="none"/>
  <!-- pen tips -->
  <polygon points="0,150 28,150 14,170" fill="#ff3d7f" opacity="0.7"/>
  <polygon points="44,150 72,150 58,170" fill="#ffa000" opacity="0.7"/>
  <polygon points="88,150 116,150 102,170" fill="#2979ff" opacity="0.7"/>
  <polygon points="132,150 160,150 146,170" fill="#388e3c" opacity="0.7"/>
  <polygon points="176,150 204,150 190,170" fill="#8e24aa" opacity="0.7"/>
  <!-- Kitty faces on caps -->
  <ellipse cx="14" cy="30" rx="10" ry="9" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
  <ellipse cx="58" cy="30" rx="10" ry="9" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
  <ellipse cx="102" cy="30" rx="10" ry="9" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
  <ellipse cx="146" cy="30" rx="10" ry="9" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
  <ellipse cx="190" cy="30" rx="10" ry="9" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
</g>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Highlighter 8 Colors</text>
</svg>''')

# ---- 12. Sticky notes ----
save_svg('prod-stickynote.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg12" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#ffe0ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg12)" width="400" height="400" rx="20"/>
<!-- sticky note pad -->
<rect x="120" y="100" width="160" height="160" rx="6" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="3"/>
<rect x="124" y="96" width="160" height="160" rx="6" fill="#ffcdd2" stroke="#ff6b9d" stroke-width="2"/>
<rect x="128" y="92" width="160" height="160" rx="6" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<!-- Kitty on top note -->
<ellipse cx="208" cy="140" rx="30" ry="26" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<ellipse cx="197" cy="137" rx="4" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="219" cy="137" rx="4" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="208" cy="144" rx="3" ry="2.2" fill="#ff6b9d"/>
<!-- small bow on note -->
<path d="M218 130 L228 124 L225 132 L228 140 L218 136 Z" fill="#ff3d7f"/>
<circle cx="218" cy="130" r="4" fill="#ff3d7f"/>
<!-- lines on notes -->
<line x1="148" y1="170" x2="268" y2="170" stroke="#ffb3d1" stroke-width="1.5" opacity="0.5"/>
<line x1="148" y1="182" x2="268" y2="182" stroke="#ffb3d1" stroke-width="1.5" opacity="0.5"/>
<line x1="148" y1="194" x2="268" y2="194" stroke="#ffb3d1" stroke-width="1.5" opacity="0.5"/>
<line x1="148" y1="206" x2="240" y2="206" stroke="#ffb3d1" stroke-width="1.5" opacity="0.5"/>
<!-- 300 sheets label -->
<rect x="145" y="290" width="110" height="30" rx="15" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="310" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="white" font-weight="bold">300 Sheets</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Sticky Notes 6 Designs</text>
</svg>''')

# ---- 13. Mug ----
save_svg('prod-mug.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg13" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#ffe0ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg13)" width="400" height="400" rx="20"/>
<!-- mug body -->
<rect x="130" y="110" width="140" height="170" rx="14" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- mug handle -->
<path d="M270 150 Q310 150 310 210 Q310 270 270 270" fill="none" stroke="#ffb3d1" stroke-width="8" stroke-linecap="round"/>
<!-- Kitty face on mug -->
<ellipse cx="200" cy="180" rx="44" ry="40" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="188" cy="174" rx="6" ry="7" fill="#1a1a1a"/>
<ellipse cx="212" cy="174" rx="6" ry="7" fill="#1a1a1a"/>
<ellipse cx="188" cy="172" rx="2.2" ry="2.5" fill="white"/>
<ellipse cx="212" cy="172" rx="2.2" ry="2.5" fill="white"/>
<ellipse cx="200" cy="184" rx="4" ry="3" fill="#ff6b9d"/>
<!-- steam -->
<path d="M185 112 Q180 92 190 82" stroke="#ffb3d1" stroke-width="2.5" fill="none" opacity="0.5" stroke-linecap="round"/>
<path d="M200 108 Q195 88 205 78" stroke="#ffb3d1" stroke-width="2.5" fill="none" opacity="0.5" stroke-linecap="round"/>
<path d="M215 112 Q210 92 220 82" stroke="#ffb3d1" stroke-width="2.5" fill="none" opacity="0.5" stroke-linecap="round"/>
<!-- "350ml" label -->
<rect x="155" y="310" width="90" height="28" rx="14" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="329" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="white" font-weight="bold">350ml</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Ceramic Mug</text>
</svg>''')

# ---- 14. Pillow ----
save_svg('prod-pillow.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg14" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#fce4ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg14)" width="400" height="400" rx="20"/>
<!-- pillow body -->
<rect x="80" y="130" width="240" height="170" rx="28" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- coral fleece texture lines -->
<line x1="90" y1="160" x2="310" y2="160" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="90" y1="180" x2="310" y2="180" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="90" y1="200" x2="310" y2="200" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="90" y1="220" x2="310" y2="220" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="90" y1="250" x2="310" y2="250" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="90" y1="270" x2="310" y2="270" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<!-- Kitty face embroidered on pillow -->
<ellipse cx="200" cy="210" rx="50" ry="44" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<ellipse cx="186" cy="204" rx="7" ry="8" fill="#1a1a1a"/>
<ellipse cx="214" cy="204" rx="7" ry="8" fill="#1a1a1a"/>
<ellipse cx="186" cy="202" rx="2.5" ry="3" fill="white"/>
<ellipse cx="214" cy="202" rx="2.5" ry="3" fill="white"/>
<ellipse cx="200" cy="216" rx="5" ry="3.5" fill="#ff6b9d"/>
<!-- embroidery stitch effect -->
<circle cx="186" cy="204" r="9" fill="none" stroke="#1a1a1a" stroke-width="0.8" stroke-dasharray="2 3" opacity="0.3"/>
<circle cx="214" cy="204" r="9" fill="none" stroke="#1a1a1a" stroke-width="0.8" stroke-dasharray="2 3" opacity="0.3"/>
<!-- 2-in-1 label -->
<rect x="140" y="320" width="120" height="30" rx="15" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="340" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white" font-weight="bold">2-in-1 Blanket</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Pillow Blanket</text>
</svg>''')

# ---- 15. Bath set ----
save_svg('prod-bath.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg15" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#ffb3d1"/>
  </radialGradient>
</defs>
<rect fill="url(#bg15)" width="400" height="400" rx="20"/>
<!-- 5 bath items arranged -->
<!-- toothbrush holder -->
<rect x="80" y="100" width="50" height="70" rx="8" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<ellipse cx="105" cy="168" rx="25" ry="8" fill="none" stroke="#ffb3d1" stroke-width="2"/>
<!-- cup -->
<rect x="160" y="108" width="50" height="62" rx="8" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- soap dish -->
<rect x="248" y="116" width="70" height="18" rx="4" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2"/>
<rect x="248" y="134" width="70" height="6" rx="2" fill="#ffcdd2"/>
<!-- small Kitty faces on each item -->
<ellipse cx="105" cy="130" rx="14" ry="12" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="185" cy="134" rx="14" ry="12" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="283" cy="128" rx="10" ry="9" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<!-- towel (bottom) -->
<rect x="80" y="210" width="240" height="80" rx="10" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- stripes on towel -->
<rect x="80" y="210" width="240" height="18" rx="10 10 0 0" fill="#ffb3d1" opacity="0.5"/>
<!-- Kitty on towel -->
<ellipse cx="200" cy="254" rx="28" ry="24" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<ellipse cx="192" cy="250" rx="4" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="208" cy="250" rx="4" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="256" rx="3" ry="2.2" fill="#ff6b9d"/>
<!-- 5pcs label -->
<rect x="140" y="320" width="120" height="30" rx="15" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="340" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="white" font-weight="bold">5 PCS Set</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Bathroom Set 5pc</text>
</svg>''')

# ---- 16. Candle ----
save_svg('prod-candle.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg16" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff8e1"/>
    <stop offset="100%" stop-color="#ffecb3"/>
  </radialGradient>
</defs>
<rect fill="url(#bg16)" width="400" height="400" rx="20"/>
<!-- candle body -->
<rect x="162" y="140" width="76" height="140" rx="6" fill="#ff3d7f" stroke="#b71c1c" stroke-width="3"/>
<!-- candle wax drip -->
<path d="M162 140 Q175 120 188 140" fill="#ff3d7f" stroke="#b71c1c" stroke-width="2"/>
<path d="M212 140 Q225 122 238 140" fill="#ff3d7f" stroke="#b71c1c" stroke-width="2"/>
<!-- flame -->
<ellipse cx="200" cy="122" rx="12" ry="22" fill="#ffd700" opacity="0.9"/>
<ellipse cx="200" cy="130" rx="6" ry="10" fill="#ff6b00" opacity="0.7"/>
<!-- wax pool -->
<ellipse cx="200" cy="280" rx="46" ry="10" fill="#f8bbd9" opacity="0.4"/>
<!-- Kitty face on candle -->
<ellipse cx="200" cy="195" rx="26" ry="22" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<ellipse cx="192" cy="192" rx="4" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="208" cy="192" rx="4" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="198" rx="3" ry="2.2" fill="#ff6b9d"/>
<!-- holder/base -->
<rect x="148" y="280" width="104" height="16" rx="8" fill="#ffd700" stroke="#ffa000" stroke-width="2"/>
<!-- 50h label -->
<rect x="155" y="320" width="90" height="26" rx="13" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="338" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white" font-weight="bold">50h Burn Time</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Scented Candle</text>
</svg>''')

# ---- 17. Hoodie ----
save_svg('prod-hoodie.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg17" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#ffb3d1"/>
  </radialGradient>
</defs>
<rect fill="url(#bg17)" width="400" height="400" rx="20"/>
<!-- hoodie body -->
<path d="M120 130 L120 330 Q120 350 140 350 L260 350 Q280 350 280 330 L280 130 Q280 110 260 110 L140 110 Q120 110 120 130 Z" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- hood -->
<path d="M148 130 Q200 40 252 130" fill="#ffcdd2" stroke="#ff6b9d" stroke-width="3"/>
<!-- zipper -->
<line x1="200" y1="130" x2="200" y2="330" stroke="#ff6b9d" stroke-width="3"/>
<!-- zipper pull -->
<circle cx="200" cy="220" r="6" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<!-- Kitty face on chest -->
<ellipse cx="200" cy="210" rx="38" ry="34" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="187" cy="206" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="213" cy="206" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="187" cy="204" rx="2" ry="2.5" fill="white"/>
<ellipse cx="213" cy="204" rx="2" rx="2.5" fill="white"/>
<ellipse cx="200" cy="216" rx="4" ry="3" fill="#ff6b9d"/>
<!-- pockets -->
<rect x="148" y="290" width="104" height="36" rx="8" fill="none" stroke="#ff6b9d" stroke-width="2.5"/>
<!-- size label -->
<rect x="155" y="320" width="90" height="26" rx="13" fill="#1a1a1a" opacity="0.8"/>
<text x="200" y="338" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white" font-weight="bold">S-XXL</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Hoodie Sweatshirt</text>
</svg>''')

# ---- 18. Sleepwear ----
save_svg('prod-sleepwear.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg18" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#e8d5f5"/>
  </radialGradient>
</defs>
<rect fill="url(#bg18)" width="400" height="400" rx="20"/>
<!-- sleepwear top -->
<rect x="130" y="100" width="140" height="120" rx="10" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- short sleeves -->
<path d="M130 110 L90 140 L110 160 L130 130" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<path d="M270 110 L310 140 L290 160 L270 130" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- Kitty all-over print on top -->
<ellipse cx="175" cy="140" rx="12" ry="10" fill="#ffb3d1" opacity="0.5"/>
<ellipse cx="220" cy="150" rx="10" ry="9" fill="#ffb3d1" opacity="0.5"/>
<ellipse cx="200" cy="160" rx="11" ry="10" fill="#ffb3d1" opacity="0.5"/>
<ellipse cx="240" cy="138" rx="9" ry="8" fill="#ffb3d1" opacity="0.5"/>
<!-- buttons -->
<circle cx="200" cy="120" r="3" fill="#ffb3d1"/>
<circle cx="200" cy="134" r="3" fill="#ffb3d1"/>
<circle cx="200" cy="148" r="3" fill="#ffb3d1"/>
<!-- pants -->
<rect x="140" y="230" width="50" height="100" rx="8" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<rect x="210" y="230" width="50" height="100" rx="8" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- Kitty on pants too -->
<ellipse cx="165" cy="270" rx="10" ry="9" fill="#ffb3d1" opacity="0.45"/>
<ellipse cx="235" cy="280" rx="9" ry="8" fill="#ffb3d1" opacity="0.45"/>
<!-- 100% cotton label -->
<rect x="148" y="348" width="104" height="26" rx="13" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="366" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white" font-weight="bold">100% Cotton</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Sleepwear Set</text>
</svg>''')

# ---- 19. Cap ----
save_svg('prod-cap.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg19" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#ffe0ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg19)" width="400" height="400" rx="20"/>
<!-- cap crown -->
<path d="M100 200 Q100 120 200 100 Q300 120 300 200" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- cap brim -->
<path d="M90 200 Q200 260 310 200" fill="#ffcdd2" stroke="#ff6b9d" stroke-width="4"/>
<!-- ventilation holes -->
<circle cx="170" cy="160" r="4" fill="#ff6b9d" opacity="0.5"/>
<circle cx="190" cy="155" r="4" fill="#ff6b9d" opacity="0.5"/>
<circle cx="210" cy="155" r="4" fill="#ff6b9d" opacity="0.5"/>
<circle cx="230" cy="160" r="4" fill="#ff6b9d" opacity="0.5"/>
<!-- Kitty embroidery on cap -->
<ellipse cx="200" cy="175" rx="30" ry="26" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="190" cy="172" rx="4.5" ry="5" fill="#1a1a1a"/>
<ellipse cx="210" cy="172" rx="4.5" ry="5" fill="#1a1a1a"/>
<ellipse cx="200" cy="180" rx="3.5" ry="2.5" fill="#ff6b9d"/>
<!-- adjustable strap (back) -->
<rect x="80" y="200" width="20" height="30" rx="4" fill="none" stroke="#ffb3d1" stroke-width="2"/>
<rect x="300" y="200" width="20" height="30" rx="4" fill="none" stroke="#ffb3d1" stroke-width="2"/>
<!-- metal buckle -->
<rect x="90" y="208" width="20" height="14" rx="3" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Baseball Cap</text>
</svg>''')

# ---- 20. T-shirt ----
save_svg('prod-tshirt.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg20" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#fce4ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg20)" width="400" height="400" rx="20"/>
<!-- T-shirt body -->
<path d="M140 110 L140 340 Q140 360 160 360 L240 360 Q260 360 260 340 L260 110 Q260 90 240 90 L220 90 Q200 70 180 90 L160 90 Q140 90 140 110 Z" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- short sleeves -->
<path d="M140 120 L95 170 L115 180 L140 140" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<path d="M260 120 L305 170 L285 180 L260 140" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- Kitty print on chest -->
<ellipse cx="200" cy="200" rx="44" ry="40" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2.5"/>
<ellipse cx="188" cy="194" rx="6" ry="7" fill="#1a1a1a"/>
<ellipse cx="212" cy="194" rx="6" ry="7" fill="#1a1a1a"/>
<ellipse cx="188" cy="192" rx="2.2" ry="2.5" fill="white"/>
<ellipse cx="212" cy="192" rx="2.2" ry="2.5" fill="white"/>
<ellipse cx="200" cy="204" rx="4.5" ry="3.5" fill="#ff6b9d"/>
<!-- small bow on print -->
<path d="M212 184 L222 178 L218 186 L222 194 L212 190 Z" fill="#ff3d7f"/>
<circle cx="212" cy="184" r="4" fill="#ff3d7f"/>
<!-- 100% cotton label -->
<rect x="155" y="320" width="90" height="26" rx="13" fill="#1a1a1a" opacity="0.8"/>
<text x="200" y="338" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white" font-weight="bold">100% Cotton</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty T-Shirt Short Sleeve</text>
</svg>''')

# ---- 21. Backpack ----
save_svg('prod-backpack.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg21" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#ffe0ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg21)" width="400" height="400" rx="20"/>
<!-- backpack body -->
<rect x="120" y="100" width="160" height="200" rx="20" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- front pocket -->
<rect x="140" y="210" width="120" height="70" rx="14" fill="#ffcdd2" stroke="#ff6b9d" stroke-width="2.5"/>
<!-- zipper on pocket -->
<line x1="160" y1="245" x2="240" y2="245" stroke="#ff6b9d" stroke-width="2.5"/>
<circle cx="200" cy="245" r="5" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<!-- shoulder straps -->
<path d="M148 110 Q120 60 140 40" stroke="#ff6b9d" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M252 110 Q280 60 260 40" stroke="#ff6b9d" stroke-width="10" fill="none" stroke-linecap="round"/>
<!-- top handle -->
<path d="M170 100 Q200 70 230 100" stroke="#ff6b9d" stroke-width="8" fill="none" stroke-linecap="round"/>
<!-- Kitty face on front -->
<ellipse cx="200" cy="175" rx="32" ry="28" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="190" cy="172" rx="4.5" ry="5" fill="#1a1a1a"/>
<ellipse cx="210" cy="172" rx="4.5" ry="5" fill="#1a1a1a"/>
<ellipse cx="200" cy="180" rx="3.5" ry="2.5" fill="#ff6b9d"/>
<!-- water resistant label -->
<rect x="142" y="330" width="116" height="28" rx="14" fill="#1a1a1a" opacity="0.8"/>
<text x="200" y="349" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white" font-weight="bold">Water Resistant</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Backpack Strawberry</text>
</svg>''')

# ---- 22. Wallet ----
save_svg('prod-wallet.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg22" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#ffb3d1"/>
  </radialGradient>
</defs>
<rect fill="url(#bg22)" width="400" height="400" rx="20"/>
<!-- wallet body -->
<rect x="120" y="130" width="160" height="110" rx="14" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- card slots visible -->
<line x1="140" y1="158" x2="280" y2="158" stroke="#ff6b9d" stroke-width="1.5" opacity="0.5"/>
<line x1="140" y1="186" x2="280" y2="186" stroke="#ff6b9d" stroke-width="1.5" opacity="0.5"/>
<!-- snap button -->
<circle cx="200" cy="220" r="6" fill="#ffd700" stroke="#ffa000" stroke-width="2"/>
<!-- Kitty face on wallet -->
<ellipse cx="200" cy="178" rx="26" ry="22" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="192" cy="175" rx="3.5" ry="4" fill="#1a1a1a"/>
<ellipse cx="208" cy="175" rx="3.5" ry="4" fill="#1a1a1a"/>
<ellipse cx="200" cy="182" rx="2.8" ry="2" fill="#ff6b9d"/>
<!-- coin purse (next to wallet) -->
<rect x="130" y="264" width="60" height="50" rx="10" fill="#e8d5f5" stroke="#ce93d8" stroke-width="3"/>
<circle cx="160" cy="275" r="5" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<!-- 8 card slots label -->
<rect x="148" y="330" width="104" height="26" rx="13" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="348" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white" font-weight="bold">8 Card Slots</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Wallet &amp; Coin Purse</text>
</svg>''')

# ---- 23. Handbag ----
save_svg('prod-handbag.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg23" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#ffebee"/>
    <stop offset="100%" stop-color="#ffcdd2"/>
  </radialGradient>
</defs>
<rect fill="url(#bg23)" width="400" height="400" rx="20"/>
<!-- bag body -->
<path d="M120 180 Q120 120 200 110 Q280 120 280 180 L280 310 Q280 350 240 350 L160 350 Q120 350 120 310 Z" fill="#ff3d7f" stroke="#b71c1c" stroke-width="4"/>
<!-- bag opening -->
<path d="M120 180 Q200 165 280 180" fill="none" stroke="#b71c1c" stroke-width="3"/>
<!-- metal chain strap -->
<path d="M140 180 Q110 120 140 70 Q170 30 200 50 Q230 30 260 70 Q290 120 260 180" fill="none" stroke="#d4a8d8" stroke-width="6" stroke-linecap="round"/>
<!-- Kitty face on bag -->
<ellipse cx="200" cy="225" rx="38" ry="34" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="187" cy="220" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="213" cy="220" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="187" cy="218" rx="2" ry="2.5" fill="white"/>
<ellipse cx="213" cy="218" rx="2" ry="2.5" fill="white"/>
<ellipse cx="200" cy="230" rx="4" ry="3" fill="#ff6b9d"/>
<!-- metal Kitty charm -->
<circle cx="260" cy="180" r="14" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2"/>
<ellipse cx="256" cy="178" rx="2.5" ry="3" fill="#1a1a1a" opacity="0.6"/>
<ellipse cx="264" cy="178" rx="2.5" ry="3" fill="#1a1a1a" opacity="0.6"/>
<!-- removable chain label -->
<rect x="142" y="330" width="116" height="28" rx="14" fill="#1a1a1a" opacity="0.8"/>
<text x="200" y="349" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white" font-weight="bold">Removable Chain</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Handbag Pink</text>
</svg>''')

# ---- 24. Lunch bag ----
save_svg('prod-lunchbag.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg24" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#fce4ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg24)" width="400" height="400" rx="20"/>
<!-- lunch bag body -->
<rect x="110" y="120" width="180" height="180" rx="18" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- insulated lining (top flap) -->
<rect x="110" y="120" width="180" height="40" rx="18 18 0 0" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2.5"/>
<!-- handle -->
<path d="M170 120 Q200 80 230 120" stroke="#ff6b9d" stroke-width="8" fill="none" stroke-linecap="round"/>
<!-- Kitty face on bag -->
<ellipse cx="200" cy="210" rx="38" ry="34" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2.5"/>
<ellipse cx="187" cy="205" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="213" cy="205" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="216" rx="4" ry="3" fill="#ff6b9d"/>
<!-- small bow on bag -->
<path d="M212 198 L222 192 L218 200 L222 208 L212 204 Z" fill="#ff3d7f"/>
<circle cx="212" cy="198" r="4" fill="#ff3d7f"/>
<!-- 4h insulation label -->
<rect x="148" y="330" width="104" height="28" rx="14" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="349" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white" font-weight="bold">4H Insulation</text>
<text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#7b0035">Hello Kitty Lunch Bag Insulated</text>
</svg>''')

print('')
print('All 24 product SVGs generated successfully!')
print('Files saved to: ' + OUT)

# ============================================================
# Now update the HTML file
# ============================================================
print('')
print('Updating HTML file...')

with open(HTML, 'r', encoding='utf-8') as f:
    content = f.read()

# Build new KT object with local image paths
kt_new = '''const KT = {
  classic:    'img/prod-classic.svg',
  pajama:    'img/prod-pajama.svg',
  xmas:       'img/prod-xmas.svg',
  rainbow:    'img/prod-rainbow.svg',
  bow:        'img/prod-bow.svg',
  necklace:   'img/prod-necklace.svg',
  bracelet:   'img/prod-bracelet.svg',
  earring:    'img/prod-earring.svg',
  notebook:   'img/prod-notebook.svg',
  pencilCase: 'img/prod-pencilcase.svg',
  highlighter:'img/prod-highlighter.svg',
  stickyNote: 'img/prod-stickynote.svg',
  mug:        'img/prod-mug.svg',
  pillow:     'img/prod-pillow.svg',
  bath:       'img/prod-bath.svg',
  candle:     'img/prod-candle.svg',
  hoodie:     'img/prod-hoodie.svg',
  moonKitty:  'img/prod-sleepwear.svg',
  cap:        'img/prod-cap.svg',
  tshirt:     'img/prod-tshirt.svg',
  backpack:   'img/prod-backpack.svg',
  wallet:     'img/prod-wallet.svg',
  handbag:    'img/prod-handbag.svg',
  lunchBag:   'img/prod-lunchbag.svg',
};'''

# Replace the KT object
kt_start = content.find('const KT = {')
if kt_start == -1:
    print('ERROR: KT object not found!')
else:
    brace = 0
    end_idx = None
    for i in range(kt_start, len(content)):
        if content[i] == '{':
            brace += 1
        elif content[i] == '}':
            brace -= 1
            if brace == 0:
                end_idx = i + 1
                # check for trailing ;
                if end_idx < len(content) and content[end_idx] == ';':
                    end_idx += 1
                break
    if end_idx is None:
        print('ERROR: Could not find end of KT object!')
    else:
        content = content[:kt_start] + kt_new + content[end_idx:]
        print('  KT object updated with local SVG images.')

# Replace SVG rendering with <img> tags in renderProducts
old1 = '<div class="w-36 h-36 flex items-center justify-center">${KT[p.svgKey] || KT.classic}</div>'
new1 = '<div class="w-36 h-36 flex items-center justify-center overflow-hidden rounded-xl"><img src="${KT[p.svgKey] || KT.classic}" alt="${p.name}" class="w-full h-full object-cover"/></div>'
content = content.replace(old1, new1)
print('  Product card images updated.')

# Replace wishlist item images
old2 = '<div class="w-14 h-14 rounded-xl flex items-center justify-center flex-shrink-0" style="background:linear-gradient(135deg,#FFE4F0,#FFF0F7);">${KT[item.svgKey] || KT.classic}</div>'
new2 = '<div class="w-14 h-14 rounded-xl flex items-center justify-center flex-shrink-0 overflow-hidden"><img src="${KT[item.svgKey] || KT.classic}" alt="${item.name}" class="w-full h-full object-cover"/></div>'
content = content.replace(old2, new2)
print('  Wishlist images updated.')

# Replace cart item images
old3 = '<div class="w-14 h-14 flex items-center justify-center rounded-xl flex-shrink-0" style="background:linear-gradient(135deg,#FFE4F0,#FFF0F7);">${KT[item.svgKey] || KT.classic}</div>'
new3 = '<div class="w-14 h-14 flex items-center justify-center rounded-xl flex-shrink-0 overflow-hidden"><img src="${KT[item.svgKey] || KT.classic}" alt="${item.name}" class="w-full h-full object-cover"/></div>'
content = content.replace(old3, new3)
print('  Cart images updated.')

# Replace product detail modal image
old4 = '<div class="w-52 h-52">${KT[p.svgKey] || KT.classic}</div>'
new4 = '<div class="w-52 h-52 overflow-hidden rounded-2xl"><img src="${KT[p.svgKey] || KT.classic}" alt="${p.name}" class="w-full h-full object-cover"/></div>'
content = content.replace(old4, new4)
print('  Product detail modal images updated.')

# Add image error fallback in JS
fallback_js = '''
  // Image error fallback - replace broken images with Kitty placeholder
  document.addEventListener('error', function(e) {
    if (e.target && e.target.tagName === 'IMG' && e.target.src.includes('img/prod-')) {
      e.target.src = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect fill="%23FFE4F0" width="200" height="200" rx="16"/><text x="50%" y="54%" dominant-baseline="middle" text-anchor="middle" font-size="72">&#x1F431;</text></svg>');
    }
  }, true);
'''
script_end = content.find('</script>')
if script_end != -1:
    content = content[:script_end] + fallback_js + '\n' + content[script_end:]
    print('  Image fallback JS added.')

# Write updated HTML
with open(HTML, 'w', encoding='utf-8') as f:
    f.write(content)

print('')
print('HTML file updated successfully!')
print('All product images now use local SVG files in img/ directory.')
