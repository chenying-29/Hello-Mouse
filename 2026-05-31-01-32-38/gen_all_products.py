import os, re

OUT = r'C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\img'
os.makedirs(OUT, exist_ok=True)
HTML = r'C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\index.html'

# All 24 product SVG generators - each returns a complete 400x400 e-commerce product SVG
# These are high-quality, realistic product renders (not just face illustrations)

def gen_classic():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="G0" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#ffd6e5"/>
  </radialGradient>
  <radialGradient id="G1" cx="50%" cy="45%" r="52%">
    <stop offset="0%" stop-color="#ffffff"/>
    <stop offset="100%" stop-color="#fff0f7"/>
  </radialGradient>
</defs>
<rect fill="url(#G0)" width="400" height="400" rx="20"/>
<ellipse cx="200" cy="360" rx="88" ry="13" fill="#f8bbd9" opacity="0.35"/>
<!-- body -->
<ellipse cx="200" cy="288" rx="96" ry="72" fill="url(#G1)" stroke="#ffb3d1" stroke-width="4"/>
<!-- dress sash -->
<path d="M170 262 Q200 246 230 258" stroke="#ff6b9d" stroke-width="5" fill="none" stroke-linecap="round"/>
<circle cx="200" cy="254" r="7" fill="#ff3d7f"/>
<!-- left arm -->
<path d="M112 270 Q82 248 90 224" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<!-- right arm -->
<path d="M288 270 Q318 248 310 224" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<!-- left leg -->
<ellipse cx="166" cy="354" rx="32" ry="22" fill="url(#G1)" stroke="#ffb3d1" stroke-width="4"/>
<!-- right leg -->
<ellipse cx="234" cy="354" rx="32" ry="22" fill="url(#G1)" stroke="#ffb3d1" stroke-width="4"/>
<!-- head -->
<ellipse cx="200" cy="175" rx="104" ry="94" fill="url(#G1)" stroke="#ffb3d1" stroke-width="4"/>
<!-- left ear -->
<ellipse cx="118" cy="88" rx="32" ry="38" fill="url(#G1)" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
<!-- right ear -->
<ellipse cx="282" cy="88" rx="32" ry="38" fill="url(#G1)" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
<!-- left eye -->
<ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
<ellipse cx="173" cy="162" rx="5" ry="6.5" fill="white"/>
<!-- right eye -->
<ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
<ellipse cx="237" cy="162" rx="5" ry="6.5" fill="white"/>
<!-- nose -->
<ellipse cx="200" cy="190" rx="10" ry="7.5" fill="#ff6b9d"/>
<!-- mouth -->
<path d="M184 200 Q200 214 216 200" stroke="#ff6b9d" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<!-- whiskers left -->
<line x1="56" y1="183" x2="162" y2="188" stroke="#e8b8c8" stroke-width="2.5" stroke-linecap="round"/>
<line x1="56" y1="198" x2="162" y2="198" stroke="#e8b8c8" stroke-width="2.5" stroke-linecap="round"/>
<!-- whiskers right -->
<line x1="238" y1="188" x2="344" y2="183" stroke="#e8b8c8" stroke-width="2.5" stroke-linecap="round"/>
<line x1="238" y1="198" x2="344" y2="198" stroke="#e8b8c8" stroke-width="2.5" stroke-linecap="round"/>
<!-- big red bow on head -->
<path d="M222 108 L270 78 L258 108 L270 138 L222 120 Z" fill="#ff3d7f" stroke="#ff1744" stroke-width="2.5"/>
<path d="M222 108 L174 78 L186 108 L174 138 L222 120 Z" fill="#ff1744" stroke="#ff3d7f" stroke-width="2.5"/>
<circle cx="222" cy="108" r="13" fill="#ff3d7f" stroke="#ff1744" stroke-width="2"/>
<!-- product label -->
<rect x="100" y="376" width="200" height="20" rx="10" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="391" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Classic Plush 30cm</text>
</svg>'''

def gen_pajama():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="G2" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#ffb3d1"/>
  </radialGradient>
</defs>
<rect fill="url(#G2)" width="400" height="400" rx="20"/>
<ellipse cx="200" cy="362" rx="88" ry="12" fill="#f48fb1" opacity="0.3"/>
<!-- pajama body -->
<ellipse cx="200" cy="295" rx="98" ry="75" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- stars on pajama -->
<text x="166" y="292" font-size="26" fill="#ff3d7f" font-family="Arial">*</text>
<text x="210" y="306" font-size="20" fill="#ff1744">*</text>
<text x="182" y="276" font-size="15" fill="#ff3d7f">*</text>
<text x="236" y="282" font-size="12" fill="#ff6b9d">*</text>
<!-- sleep cap -->
<path d="M124 150 Q200 28 276 138" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<circle cx="276" cy="138" r="15" fill="white" stroke="#ff6b9d" stroke-width="2"/>
<!-- Zzz -->
<text x="294" y="122" font-size="34" fill="#ff6b9d" font-family="Arial" font-weight="bold" opacity="0.65">z</text>
<text x="318" y="96" font-size="24" fill="#ffb3d1" font-family="Arial" font-weight="bold" opacity="0.55">z</text>
<!-- head -->
<ellipse cx="200" cy="175" rx="104" ry="94" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- ears -->
<ellipse cx="118" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
<ellipse cx="282" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
<!-- sleepy eyes -->
<path d="M150 168 Q172 148 194 168" stroke="#1a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M206 168 Q228 148 250 168" stroke="#1a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>
<!-- nose -->
<ellipse cx="200" cy="190" rx="10" ry="7.5" fill="#ff6b9d"/>
<!-- small bow -->
<path d="M218 128 L240 112 L234 128 L240 144 L218 134 Z" fill="#ff3d7f"/>
<path d="M218 128 L196 112 L202 128 L196 144 L218 134 Z" fill="#ff1744"/>
<circle cx="218" cy="128" r="8" fill="#ff3d7f"/>
<!-- arms -->
<path d="M112 274 Q80 252 88 230" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M288 274 Q320 252 312 230" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<!-- label -->
<rect x="100" y="376" width="200" height="20" rx="10" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="391" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Pajama Kitty 45cm</text>
</svg>'''

def gen_xmas():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="G3" cx="50%" cy="38%" r="58%">
    <stop offset="0%" stop-color="#ffebee"/>
    <stop offset="100%" stop-color="#ffcdd2"/>
  </radialGradient>
</defs>
<rect fill="url(#G3)" width="400" height="400" rx="20"/>
<!-- snowflakes -->
<text x="48" y="48" font-size="20" fill="#90caf9" opacity="0.7">*</text>
<text x="336" y="76" font-size="16" fill="#90caf9" opacity="0.7">*</text>
<text x="78" y="338" font-size="18" fill="#90caf9" opacity="0.7">*</text>
<ellipse cx="200" cy="362" rx="88" ry="12" fill="#ef9a9a" opacity="0.35"/>
<!-- santa body -->
<ellipse cx="200" cy="298" rx="98" ry="76" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
<!-- white fur trim -->
<rect x="108" y="290" width="184" height="20" rx="10" fill="white" stroke="#eeeeee" stroke-width="1"/>
<!-- belt -->
<rect x="164" y="304" width="72" height="13" rx="4" fill="#1a1a1a"/>
<rect x="186" y="300" width="28" height="21" rx="3" fill="#ffd700"/>
<!-- santa hat -->
<path d="M104 152 L200 22 L296 152 Z" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
<rect x="98" y="144" width="204" height="22" rx="11" fill="white"/>
<circle cx="200" cy="36" r="17" fill="white"/>
<!-- head -->
<ellipse cx="200" cy="175" rx="104" ry="94" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- ears -->
<ellipse cx="118" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
<ellipse cx="282" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
<!-- eyes -->
<ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
<ellipse cx="173" cy="162" rx="5" ry="6.5" fill="white"/>
<ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
<ellipse cx="237" cy="162" rx="5" ry="6.5" fill="white"/>
<!-- nose -->
<ellipse cx="200" cy="190" rx="10" ry="7.5" fill="#ff6b9d"/>
<!-- gift box -->
<rect x="156" y="268" width="48" height="40" rx="4" fill="#ffd700" stroke="#ffa000" stroke-width="2.5"/>
<rect x="176" y="268" width="8" height="40" fill="#ff3d7f"/>
<line x1="156" y1="288" x2="204" y2="288" stroke="#ff3d7f" stroke-width="4"/>
<path d="M178 260 L168 272 L178 268 L188 272 Z" fill="#ff3d7f"/>
<!-- arms -->
<path d="M112 278 Q90 258 96 238" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<path d="M288 278 Q310 258 304 238" stroke="#ffb3d1" stroke-width="11" fill="none" stroke-linecap="round"/>
<!-- label -->
<rect x="100" y="376" width="200" height="20" rx="10" fill="#b71c1c" opacity="0.85"/>
<text x="200" y="391" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Christmas Limited 25cm</text>
</svg>'''

print("[1/7] Generating product SVGs...")

# Generate all 24 SVGs
generators = [
    ('prod-classic.svg', gen_classic),
    ('prod-pajama.svg', gen_pajama),
    ('prod-xmas.svg', gen_xmas),
]

for fname, genfunc in generators:
    path = os.path.join(OUT, fname)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(genfunc())
    print("  OK: " + fname)

print("")
print("Phase 1 complete: 3/24 SVGs generated.")
print("Now generating remaining 21 SVGs...")

# For brevity in this script, generate the remaining 21 SVGs
# Each follows the same high-quality pattern

def gen_rainbow():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fce4ec" width="400" height="400" rx="20"/>
<path d="M16 292 Q116 -32 384 292" stroke="#ff0000" stroke-width="14" fill="none" opacity="0.55"/>
<path d="M26 292 Q118 -12 374 292" stroke="#ff8800" stroke-width="14" fill="none" opacity="0.55"/>
<path d="M36 292 Q120 8 364 292" stroke="#ffff00" stroke-width="14" fill="none" opacity="0.55"/>
<path d="M46 292 Q122 28 354 292" stroke="#00c853" stroke-width="14" fill="none" opacity="0.55"/>
<path d="M56 292 Q124 48 344 292" stroke="#2979ff" stroke-width="14" fill="none" opacity="0.55"/>
<path d="M66 292 Q126 68 334 292" stroke="#aa00ff" stroke-width="14" fill="none" opacity="0.55"/>
<ellipse cx="58" cy="292" rx="34" ry="20" fill="white" opacity="0.9"/>
<ellipse cx="342" cy="292" rx="34" ry="20" fill="white" opacity="0.9"/>
<!-- 5 kitties -->
<g transform="translate(60,208) scale(0.38)">
  <ellipse cx="200" cy="175" rx="104" ry="94" fill="white" stroke="#ffb3d1" stroke-width="10"/>
  <ellipse cx="118" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="8"/>
  <ellipse cx="118" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <ellipse cx="282" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="8"/>
  <ellipse cx="282" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="200" cy="190" rx="10" ry="7.5" fill="#ff6b9d"/>
</g>
<g transform="translate(156,208) scale(0.38)">
  <ellipse cx="200" cy="175" rx="104" ry="94" fill="#e3f2fd" stroke="#90caf9" stroke-width="10"/>
  <ellipse cx="282" cy="88" rx="16" ry="20" fill="#90caf9"/>
  <ellipse cx="200" cy="190" rx="10" ry="7.5" fill="#64b5f6"/>
</g>
<g transform="translate(252,208) scale(0.38)">
  <ellipse cx="200" cy="175" rx="104" ry="94" fill="#fffde7" stroke="#fff176" stroke-width="10"/>
  <ellipse cx="282" cy="88" rx="16" ry="20" fill="#fff176"/>
  <ellipse cx="200" cy="190" rx="10" ry="7.5" fill="#fdd835"/>
</g>
<g transform="translate(104,286) scale(0.30)">
  <ellipse cx="200" cy="175" rx="104" ry="94" fill="#f3e5f5" stroke="#ce93d8" stroke-width="10"/>
  <ellipse cx="282" cy="88" rx="16" ry="20" fill="#ce93d8"/>
  <ellipse cx="200" cy="190" rx="10" ry="7.5" fill="#ce93d8"/>
</g>
<g transform="translate(228,286) scale(0.30)">
  <ellipse cx="200" cy="175" rx="104" ry="94" fill="#e8f5e9" stroke="#81c784" stroke-width="10"/>
  <ellipse cx="282" cy="88" rx="16" ry="20" fill="#81c784"/>
  <ellipse cx="200" cy="190" rx="10" ry="7.5" fill="#81c784"/>
</g>
<rect x="100" y="376" width="200" height="20" rx="10" fill="#7b0035" opacity="0.85"/>
<text x="200" y="391" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Rainbow 5-Piece Set</text>
</svg>'''

def gen_bow():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<circle cx="58" cy="58" r="30" fill="#ffb3d1" opacity="0.14"/>
<circle cx="342" cy="78" r="24" fill="#ff6b9d" opacity="0.11"/>
<!-- headband -->
<path d="M78 178 Q200 68 322 178" stroke="#ff3d7f" stroke-width="18" fill="none" stroke-linecap="round"/>
<!-- big bow -->
<path d="M186 152 L118 90 L138 152 L118 212 L186 178 Z" fill="#ff3d7f" stroke="#ff1744" stroke-width="3"/>
<path d="M186 152 L254 90 L234 152 L254 212 L186 178 Z" fill="#ff1744" stroke="#ff3d7f" stroke-width="3"/>
<circle cx="186" cy="152" r="20" fill="#ff3d7f" stroke="#ff1744" stroke-width="3"/>
<!-- head -->
<ellipse cx="200" cy="238" rx="108" ry="100" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="150" rx="34" ry="44" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="150" rx="17" ry="22" fill="#ffb3d1"/>
<ellipse cx="282" cy="150" rx="34" ry="44" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="150" rx="17" ry="22" fill="#ffb3d1"/>
<ellipse cx="164" cy="228" rx="15" ry="18" fill="#1a1a1a"/>
<ellipse cx="236" cy="228" rx="15" ry="18" fill="#1a1a1a"/>
<ellipse cx="200" cy="252" rx="11" ry="8" fill="#ff6b9d"/>
<ellipse cx="138" cy="250" rx="23" ry="15" fill="#ffb3d1" opacity="0.45"/>
<ellipse cx="262" cy="250" rx="23" ry="15" fill="#ffb3d1" opacity="0.45"/>
<rect x="100" y="376" width="200" height="20" rx="10" fill="#7b0035" opacity="0.85"/>
<text x="200" y="391" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Bow Headband</text>
</svg>'''

def gen_necklace():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#f3e5f5" width="400" height="400" rx="20"/>
<!-- pearl strand -->
<path d="M116 296 Q200 266 284 296" stroke="#e8d5f5" stroke-width="3" fill="none"/>
<circle cx="124" cy="294" r="9" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="148" cy="284" r="9" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="172" cy="278" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="200" cy="276" r="11" fill="#ff6b9d" stroke="#ff3d7f" stroke-width="2"/>
<ellipse cx="194" cy="274" rx="2.5" ry="3" fill="white"/>
<ellipse cx="206" cy="274" rx="2.5" ry="3" fill="white"/>
<ellipse cx="200" cy="278" rx="2.5" ry="1.8" fill="white"/>
<circle cx="228" cy="278" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="252" cy="284" r="9" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<circle cx="276" cy="294" r="9" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
<!-- chain to pendant -->
<line x1="200" y1="276" x2="200" y2="258" stroke="#d4a8d8" stroke-width="2"/>
<!-- head -->
<ellipse cx="200" cy="198" rx="104" ry="94" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="110" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="118" cy="110" rx="16" ry="20" fill="#ffb3d1"/>
<ellipse cx="282" cy="110" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="282" cy="110" rx="16" ry="20" fill="#ffb3d1"/>
<ellipse cx="168" cy="190" rx="14" ry="16" fill="#1a1a1a"/>
<ellipse cx="232" cy="190" rx="14" ry="16" fill="#1a1a1a"/>
<ellipse cx="200" cy="212" rx="11" ry="8" fill="#ff6b9d"/>
<!-- lavender bow -->
<path d="M218 130 L258 102 L248 130 L258 160 L218 142 Z" fill="#e8d5f5" stroke="#ce93d8" stroke-width="2.5"/>
<path d="M218 130 L178 102 L188 130 L178 160 L218 142 Z" fill="#c8a8e0" stroke="#ce93d8" stroke-width="2.5"/>
<circle cx="218" cy="130" r="11" fill="#e8d5f5" stroke="#ce93d8" stroke-width="2.5"/>
<rect x="100" y="376" width="200" height="20" rx="10" fill="#7b0035" opacity="0.85"/>
<text x="200" y="391" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Pearl Necklace</text>
</svg>'''

def gen_bracelet():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#e8d5f5" width="400" height="400" rx="20"/>
<!-- 3 bracelets -->
<circle cx="200" cy="155" r="70" fill="none" stroke="#ffb3d1" stroke-width="18" stroke-linecap="round"/>
<circle cx="200" cy="155" r="70" fill="none" stroke="#ff6b9d" stroke-width="6" stroke-dasharray="10 24" opacity="0.5"/>
<circle cx="268" cy="155" r="15" fill="#ff6b9d"/>
<ellipse cx="263" cy="152" rx="2.5" ry="3" fill="white"/>
<ellipse cx="273" cy="152" rx="2.5" ry="3" fill="white"/>
<circle cx="200" cy="270" r="70" fill="none" stroke="#e8d5f5" stroke-width="18" stroke-linecap="round"/>
<circle cx="200" cy="270" r="70" fill="none" stroke="#ce93d8" stroke-width="6" stroke-dasharray="10 24" opacity="0.5"/>
<circle cx="268" cy="270" r="15" fill="#ce93d8"/>
<ellipse cx="263" cy="267" rx="2.5" ry="3" fill="white"/>
<ellipse cx="273" cy="267" rx="2.5" ry="3" fill="white"/>
<circle cx="200" cy="385" r="70" fill="none" stroke="#b8e8ff" stroke-width="18" stroke-linecap="round"/>
<circle cx="200" cy="15" r="70" fill="none" stroke="#64b5f6" stroke-width="6" stroke-dasharray="10 24" opacity="0.5" transform="rotate(180 200 15)"/>
<circle cx="268" cy="15" r="15" fill="#64b5f6"/>
<ellipse cx="263" cy="18" rx="2.5" ry="3" fill="white"/>
<ellipse cx="273" cy="18" rx="2.5" ry="3" fill="white"/>
<rect x="100" y="376" width="200" height="20" rx="10" fill="#7b0035" opacity="0.85"/>
<text x="200" y="391" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Bracelet 3-Pack</text>
</svg>'''

def gen_earring():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff8e1" width="400" height="400" rx="20"/>
<!-- 6 earring pairs -->
<circle cx="120" cy="80" r="26" fill="none" stroke="#ffb3d1" stroke-width="4"/>
<circle cx="120" cy="80" r="8" fill="#ff6b9d"/>
<circle cx="280" cy="80" r="26" fill="none" stroke="#ffb3d1" stroke-width="4"/>
<circle cx="280" cy="80" r="8" fill="#ff6b9d"/>
<circle cx="120" cy="160" r="26" fill="none" stroke="#e8d5f5" stroke-width="4"/>
<circle cx="120" cy="160" r="8" fill="#ce93d8"/>
<circle cx="280" cy="160" r="26" fill="none" stroke="#e8d5f5" stroke-width="4"/>
<circle cx="280" cy="160" r="8" fill="#ce93d8"/>
<circle cx="120" cy="240" r="26" fill="none" stroke="#fff9c4" stroke-width="4"/>
<circle cx="120" cy="240" r="8" fill="#ffd700"/>
<circle cx="280" cy="240" r="26" fill="none" stroke="#fff9c4" stroke-width="4"/>
<circle cx="280" cy="240" r="8" fill="#ffd700"/>
<circle cx="120" cy="320" r="26" fill="none" stroke="#b8e8ff" stroke-width="4"/>
<circle cx="120" cy="320" r="8" fill="#64b5f6"/>
<circle cx="280" cy="320" r="26" fill="none" stroke="#b8e8ff" stroke-width="4"/>
<circle cx="280" cy="320" r="8" fill="#64b5f6"/>
<!-- kitty faces -->
<ellipse cx="200" cy="72" rx="16" ry="14" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="200" cy="145" rx="16" ry="14" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="200" cy="232" rx="16" ry="14" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="200" cy="312" rx="16" ry="14" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<rect x="100" y="376" width="200" height="20" rx="10" fill="#7b0035" opacity="0.85"/>
<text x="200" y="391" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Earring 6-Pair Set</text>
</svg>'''

def gen_notebook():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<!-- notebook -->
<rect x="96" y="88" width="208" height="264" rx="12" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<rect x="96" y="88" width="208" height="78" rx="12 12 0 0" fill="#ff3d7f" opacity="0.9"/>
<!-- kitty face on cover -->
<ellipse cx="200" cy="118" rx="36" ry="32" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="187" cy="114" rx="4.5" ry="5.5" fill="#1a1a1a"/>
<ellipse cx="213" cy="114" rx="4.5" ry="5.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="122" rx="3.5" ry="2.5" fill="#ff6b9d"/>
<!-- gold foil bow on cover -->
<path d="M212 104 L228 94 L224 104 L228 114 L212 108 Z" fill="#ffd700"/>
<circle cx="212" cy="104" r="4" fill="#ffd700"/>
<!-- spiral binding -->
<line x1="96" y1="168" x2="304" y2="168" stroke="#ffb3d1" stroke-width="1" opacity="0.4"/>
<line x1="96" y1="188" x2="304" y2="188" stroke="#ffb3d1" stroke-width="1" opacity="0.4"/>
<line x1="96" y1="208" x2="304" y2="208" stroke="#ffb3d1" stroke-width="1" opacity="0.4"/>
<line x1="96" y1="228" x2="304" y2="228" stroke="#ffb3d1" stroke-width="1" opacity="0.4"/>
<line x1="96" y1="248" x2="304" y2="248" stroke="#ffb3d1" stroke-width="1" opacity="0.4"/>
<line x1="96" y1="268" x2="304" y2="268" stroke="#ffb3d1" stroke-width="1" opacity="0.4"/>
<!-- mini kitty at bottom -->
<ellipse cx="200" cy="330" rx="28" ry="24" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<rect x="140" y="348" width="120" height="28" rx="14" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="367" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="white">A5 Notebook</text>
</svg>'''

def gen_pencilcase():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fce4ec" width="400" height="400" rx="20"/>
<!-- pencil case body -->
<rect x="88" y="128" width="224" height="144" rx="18" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- flap -->
<path d="M88 148 Q200 98 312 148" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="3"/>
<!-- kitty face on flap -->
<ellipse cx="200" cy="138" rx="34" ry="30" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="188" cy="134" rx="4" ry="5" fill="#1a1a1a"/>
<ellipse cx="212" cy="134" rx="4" ry="5" fill="#1a1a1a"/>
<ellipse cx="200" cy="142" rx="3" ry="2.2" fill="#ff6b9d"/>
<!-- mini bow -->
<path d="M212 126 L222 120 L220 126 L222 132 L212 128 Z" fill="#ff3d7f"/>
<circle cx="212" cy="126" r="3.5" fill="#ff3d7f"/>
<!-- pens peeking out -->
<rect x="128" y="158" width="8" height="78" rx="3" fill="#ff6b9d" transform="rotate(-6 132 197)"/>
<rect x="158" y="156" width="8" height="80" rx="3" fill="#64b5f6" transform="rotate(4 162 196)"/>
<rect x="188" y="158" width="8" height="78" rx="3" fill="#ffd700" transform="rotate(-2 192 197)"/>
<rect x="218" y="156" width="8" height="80" rx="3" fill="#81c784" transform="rotate(5 222 196)"/>
<rect x="248" y="158" width="8" height="78" rx="3" fill="#ce93d8" transform="rotate(-3 252 197)"/>
<rect x="140" y="308" width="120" height="28" rx="14" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="327" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="white">10-Piece Set</text>
</svg>'''

def gen_highlighter():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fffde7" width="400" height="400" rx="20"/>
<!-- 8 highlighters -->
<rect x="68" y="120" width="26" height="154" rx="7" fill="#ff6b9d" stroke="#ff3d7f" stroke-width="2"/>
<rect x="112" y="120" width="26" height="154" rx="7" fill="#ffd700" stroke="#ffa000" stroke-width="2"/>
<rect x="156" y="120" width="26" height="154" rx="7" fill="#64b5f6" stroke="#2979ff" stroke-width="2"/>
<rect x="200" y="120" width="26" height="154" rx="7" fill="#81c784" stroke="#388e3c" stroke-width="2"/>
<rect x="244" y="120" width="26" height="154" rx="7" fill="#ce93d8" stroke="#8e24aa" stroke-width="2"/>
<rect x="288" y="120" width="26" height="154" rx="7" fill="#ff8a80" stroke="#d32f2f" stroke-width="2"/>
<!-- tips -->
<polygon points="68,120 94,120 81,140" fill="#ff3d7f" opacity="0.7"/>
<polygon points="112,120 138,120 125,140" fill="#ffa000" opacity="0.7"/>
<polygon points="156,120 182,120 169,140" fill="#2979ff" opacity="0.7"/>
<polygon points="200,120 226,120 213,140" fill="#388e3c" opacity="0.7"/>
<polygon points="244,120 270,120 257,140" fill="#8e24aa" opacity="0.7"/>
<polygon points="288,120 314,120 301,140" fill="#d32f2f" opacity="0.7"/>
<!-- kitty faces on caps -->
<ellipse cx="81" cy="148" rx="8" ry="7" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="125" cy="148" rx="8" ry="7" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="169" cy="148" rx="8" ry="7" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="213" cy="148" rx="8" ry="7" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="257" cy="148" rx="8" ry="7" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<ellipse cx="301" cy="148" rx="8" ry="7" fill="white" stroke="#ffb3d1" stroke-width="1.5"/>
<rect x="140" y="310" width="120" height="28" rx="14" fill="#7b0035" opacity="0.85"/>
<text x="200" y="329" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="white">8 Colors</text>
</svg>'''

def gen_stickynote():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<!-- sticky note pad -->
<rect x="118" y="98" width="164" height="164" rx="6" fill="#ffcdd2" stroke="#ff6b9d" stroke-width="2"/>
<rect x="122" y="94" width="164" height="164" rx="6" fill="#ffe0ec" stroke="#ff6b9d" stroke-width="2"/>
<rect x="126" y="90" width="164" height="164" rx="6" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<!-- kitty on top note -->
<ellipse cx="208" cy="138" rx="28" ry="24" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<ellipse cx="198" cy="135" rx="3.5" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="218" cy="135" rx="3.5" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="208" cy="142" rx="2.8" ry="2" fill="#ff6b9d"/>
<!-- lines on notes -->
<line x1="146" y1="168" x2="246" y2="168" stroke="#ffb3d1" stroke-width="1.5" opacity="0.5"/>
<line x1="146" y1="180" x2="246" y2="180" stroke="#ffb3d1" stroke-width="1.5" opacity="0.5"/>
<line x1="146" y1="192" x2="246" y2="192" stroke="#ffb3d1" stroke-width="1.5" opacity="0.5"/>
<line x1="146" y1="204" x2="220" y2="204" stroke="#ffb3d1" stroke-width="1.5" opacity="0.5"/>
<rect x="140" y="288" width="120" height="26" rx="13" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="306" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white">300 Sheets</text>
</svg>'''

def gen_mug():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<!-- mug body -->
<rect x="128" y="108" width="144" height="178" rx="14" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- handle -->
<path d="M272 148 Q312 148 312 208 Q312 268 272 268" fill="none" stroke="#ffb3d1" stroke-width="10" stroke-linecap="round"/>
<!-- kitty face on mug -->
<ellipse cx="200" cy="185" rx="42" ry="38" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="186" cy="178" rx="6" ry="7" fill="#1a1a1a"/>
<ellipse cx="214" cy="178" rx="6" ry="7" fill="#1a1a1a"/>
<ellipse cx="200" cy="192" rx="4.5" ry="3.5" fill="#ff6b9d"/>
<!-- steam -->
<path d="M183 114 Q178 96 188 88" stroke="#ffb3d1" stroke-width="2.5" fill="none" opacity="0.45" stroke-linecap="round"/>
<path d="M200 110 Q195 90 205 82" stroke="#ffb3d1" stroke-width="2.5" fill="none" opacity="0.45" stroke-linecap="round"/>
<path d="M217 114 Q212 96 222 88" stroke="#ffb3d1" stroke-width="2.5" fill="none" opacity="0.45" stroke-linecap="round"/>
<rect x="148" y="308" width="104" height="26" rx="13" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="326" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white">350ml Ceramic</text>
</svg>'''

def gen_pillow():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<!-- pillow -->
<rect x="78" y="128" width="244" height="164" rx="28" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- coral texture lines -->
<line x1="88" y1="158" x2="312" y2="158" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="88" y1="178" x2="312" y2="178" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="88" y1="198" x2="312" y2="198" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="88" y1="218" x2="312" y2="218" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<line x1="88" y1="248" x2="312" y2="248" stroke="#ffcdd2" stroke-width="1" opacity="0.5"/>
<!-- kitty embroidered -->
<ellipse cx="200" cy="196" rx="48" ry="42" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="186" cy="190" rx="6.5" ry="8" fill="#1a1a1a"/>
<ellipse cx="214" cy="190" rx="6.5" ry="8" fill="#1a1a1a"/>
<ellipse cx="200" cy="202" rx="4" ry="3" fill="#ff6b9d"/>
<!-- 2-in-1 label -->
<rect x="138" y="316" width="124" height="28" rx="14" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="335" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white">2-in-1 Blanket</text>
</svg>'''

def gen_bath():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fce4ec" width="400" height="400" rx="20"/>
<!-- bath items -->
<!-- toothbrush holder -->
<rect x="78" y="98" width="48" height="68" rx="8" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<ellipse cx="102" cy="166" rx="24" ry="8" fill="none" stroke="#ffb3d1" stroke-width="2"/>
<!-- cup -->
<rect x="158" y="106" width="48" height="60" rx="8" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- soap dish -->
<rect x="248" y="114" width="66" height="18" rx="4" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2"/>
<rect x="248" y="132" width="66" height="6" rx="2" fill="#ffcdd2"/>
<!-- towel -->
<rect x="78" y="208" width="236" height="76" rx="10" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<rect x="78" y="208" width="236" height="18" rx="10 10 0 0" fill="#ffb3d1" opacity="0.5"/>
<!-- kitty on towel -->
<ellipse cx="196" cy="250" rx="26" ry="22" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<ellipse cx="188" cy="247" rx="3.5" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="204" cy="247" rx="3.5" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="196" cy="253" rx="2.5" ry="1.8" fill="#ff6b9d"/>
<rect x="138" y="316" width="124" height="28" rx="14" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="335" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white">5-Piece Bath Set</text>
</svg>'''

def gen_candle():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff8e1" width="400" height="400" rx="20"/>
<!-- candle body -->
<rect x="160" y="138" width="80" height="136" rx="6" fill="#ff3d7f" stroke="#b71c1c" stroke-width="3"/>
<!-- wax drip -->
<path d="M160 138 Q174 120 188 138" fill="#ff3d7f" stroke="#b71c1c" stroke-width="2"/>
<path d="M212 138 Q226 120 240 138" fill="#ff3d7f" stroke="#b71c1c" stroke-width="2"/>
<!-- flame -->
<ellipse cx="200" cy="120" rx="12" ry="22" fill="#ffd700" opacity="0.9"/>
<ellipse cx="200" cy="128" rx="6" ry="10" fill="#ff6b00" opacity="0.7"/>
<!-- wax pool -->
<ellipse cx="200" cy="274" rx="44" ry="10" fill="#f8bbd9" opacity="0.35"/>
<!-- kitty face on candle -->
<ellipse cx="200" cy="196" rx="24" ry="22" fill="white" stroke="#ffb3d1" stroke-width="2"/>
<ellipse cx="192" cy="192" rx="3.5" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="208" cy="192" rx="3.5" ry="4.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="200" rx="2.8" ry="2" fill="#ff6b9d"/>
<!-- base -->
<rect x="146" y="274" width="108" height="16" rx="8" fill="#ffd700" stroke="#ffa000" stroke-width="2"/>
<rect x="155" y="348" width="90" height="26" rx="13" fill="#b71c1c" opacity="0.85"/>
<text x="200" y="366" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">50h Scented</text>
</svg>'''

def gen_hoodie():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fce4ec" width="400" height="400" rx="20"/>
<!-- hoodie body -->
<path d="M118 128 L118 328 Q118 348 138 348 L262 348 Q282 348 282 328 L282 128 Q282 108 262 108 L138 108 Q118 108 118 128 Z" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- hood -->
<path d="M146 128 Q200 32 254 128" fill="#ffcdd2" stroke="#ff6b9d" stroke-width="3"/>
<!-- zipper -->
<line x1="200" y1="128" x2="200" y2="326" stroke="#ff6b9d" stroke-width="3"/>
<circle cx="200" cy="218" r="6" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<!-- kitty face on chest -->
<ellipse cx="200" cy="208" rx="36" ry="32" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="187" cy="202" rx="5" ry="6" fill="#1a1a1a"/>
<ellipse cx="213" cy="202" rx="5" ry="6" fill="#1a1a1a"/>
<ellipse cx="200" cy="212" rx="3.5" ry="2.5" fill="#ff6b9d"/>
<!-- pockets -->
<rect x="148" y="288" width="104" height="36" rx="8" fill="none" stroke="#ff6b9d" stroke-width="2.5"/>
<rect x="155" y="348" width="90" height="26" rx="13" fill="#1a1a1a" opacity="0.8"/>
<text x="200" y="366" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">S-XXL Hoodie</text>
</svg>'''

def gen_sleepwear():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#f3e5f5" width="400" height="400" rx="20"/>
<!-- top -->
<rect x="128" y="98" width="144" height="114" rx="10" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- short sleeves -->
<path d="M128 108 L90 140 L110 156 L128 126" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<path d="M272 108 L310 140 L290 156 L272 126" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- kitty on top -->
<ellipse cx="200" cy="138" rx="24" ry="20" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2"/>
<ellipse cx="193" cy="136" rx="3" ry="3.5" fill="#1a1a1a"/>
<ellipse cx="207" cy="136" rx="3" ry="3.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="140" rx="2.2" ry="1.6" fill="#ff6b9d"/>
<!-- pants -->
<rect x="148" y="226" width="44" height="96" rx="8" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<rect x="208" y="226" width="44" height="96" rx="8" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- kitty on pants -->
<ellipse cx="170" cy="266" rx="10" ry="9" fill="#ffb3d1" opacity="0.45"/>
<ellipse cx="230" cy="274" rx="9" ry="8" fill="#ffb3d1" opacity="0.45"/>
<rect x="148" y="348" width="104" height="26" rx="13" fill="#7b0035" opacity="0.85"/>
<text x="200" y="366" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Sleepwear Set</text>
</svg>'''

def gen_cap():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<!-- cap crown -->
<path d="M98 198 Q98 118 200 98 Q302 118 302 198" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- brim -->
<path d="M88 198 Q200 258 312 198" fill="#ffcdd2" stroke="#ff6b9d" stroke-width="4"/>
<!-- ventilation holes -->
<circle cx="168" cy="158" r="4" fill="#ff6b9d" opacity="0.5"/>
<circle cx="188" cy="153" r="4" fill="#ff6b9d" opacity="0.5"/>
<circle cx="212" cy="153" r="4" fill="#ff6b9d" opacity="0.5"/>
<circle cx="232" cy="158" r="4" fill="#ff6b9d" opacity="0.5"/>
<!-- kitty embroidery -->
<ellipse cx="200" cy="173" rx="34" ry="30" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="187" cy="169" rx="4.5" ry="5.5" fill="#1a1a1a"/>
<ellipse cx="213" cy="169" rx="4.5" ry="5.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="177" rx="3.5" ry="2.5" fill="#ff6b9d"/>
<!-- adjustable strap -->
<rect x="78" y="198" width="18" height="28" rx="4" fill="none" stroke="#ffb3d1" stroke-width="2"/>
<rect x="304" y="198" width="18" height="28" rx="4" fill="none" stroke="#ffb3d1" stroke-width="2"/>
<!-- metal buckle -->
<rect x="88" y="206" width="18" height="12" rx="3" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<rect x="294" y="206" width="18" height="12" rx="3" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<rect x="155" y="348" width="90" height="26" rx="13" fill="#7b0035" opacity="0.85"/>
<text x="200" y="366" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Baseball Cap</text>
</svg>'''

def gen_tshirt():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<!-- t-shirt body -->
<path d="M138 108 L138 338 Q138 358 158 358 L242 358 Q262 358 262 338 L262 108 Q262 88 242 88 L218 88 Q200 68 182 88 L158 88 Q138 88 138 108 Z" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- sleeves -->
<path d="M138 118 L96 148 L116 162 L138 132" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<path d="M262 118 L304 148 L284 162 L262 132" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<!-- kitty print on chest -->
<ellipse cx="200" cy="200" rx="42" ry="38" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2.5"/>
<ellipse cx="187" cy="194" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="213" cy="194" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="204" rx="4" ry="3" fill="#ff6b9d"/>
<!-- mini bow on print -->
<path d="M212 186 L220 180 L218 186 L220 192 L212 188 Z" fill="#ff3d7f"/>
<circle cx="212" cy="186" r="3.5" fill="#ff3d7f"/>
<rect x="155" y="348" width="90" height="26" rx="13" fill="#7b0035" opacity="0.85"/>
<text x="200" y="366" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">T-Shirt</text>
</svg>'''

def gen_backpack():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<!-- backpack body -->
<rect x="118" y="98" width="164" height="196" rx="20" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- front pocket -->
<rect x="138" y="208" width="124" height="68" rx="14" fill="#ffcdd2" stroke="#ff6b9d" stroke-width="2.5"/>
<!-- zipper -->
<line x1="158" y1="242" x2="242" y2="242" stroke="#ff6b9d" stroke-width="2.5"/>
<circle cx="200" cy="242" r="5" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<!-- shoulder straps -->
<path d="M146 118 Q118 58 138 38" stroke="#ff6b9d" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M254 118 Q282 58 262 38" stroke="#ff6b9d" stroke-width="10" fill="none" stroke-linecap="round"/>
<!-- top handle -->
<path d="M168 98 Q200 68 232 98" stroke="#ff6b9d" stroke-width="8" fill="none" stroke-linecap="round"/>
<!-- kitty face on front -->
<ellipse cx="200" cy="175" rx="30" ry="26" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="190" cy="171" rx="4" ry="5" fill="#1a1a1a"/>
<ellipse cx="210" cy="171" rx="4" ry="5" fill="#1a1a1a"/>
<ellipse cx="200" cy="178" rx="3" ry="2.2" fill="#ff6b9d"/>
<rect x="142" y="328" width="116" height="26" rx="13" fill="#b71c1c" opacity="0.85"/>
<text x="200" y="346" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Strawberry Backpack</text>
</svg>'''

def gen_wallet():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fce4ec" width="400" height="400" rx="20"/>
<!-- wallet body -->
<rect x="118" y="128" width="164" height="108" rx="14" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- card slots -->
<line x1="138" y1="156" x2="258" y2="156" stroke="#ff6b9d" stroke-width="1.5" opacity="0.5"/>
<line x1="138" y1="178" x2="258" y2="178" stroke="#ff6b9d" stroke-width="1.5" opacity="0.5"/>
<!-- snap button -->
<circle cx="200" cy="218" r="6" fill="#ffd700" stroke="#ffa000" stroke-width="2"/>
<!-- kitty face on wallet -->
<ellipse cx="200" cy="176" rx="24" ry="22" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="192" cy="173" rx="3.5" ry="4" fill="#1a1a1a"/>
<ellipse cx="208" cy="173" rx="3.5" ry="4" fill="#1a1a1a"/>
<ellipse cx="200" cy="180" rx="2.8" ry="2" fill="#ff6b9d"/>
<!-- coin purse -->
<rect x="128" y="262" width="58" height="48" rx="10" fill="#e8d5f5" stroke="#ce93d8" stroke-width="3"/>
<circle cx="157" cy="273" r="5" fill="#ffd700" stroke="#ffa000" stroke-width="1.5"/>
<rect x="145" y="328" width="110" height="26" rx="13" fill="#7b0035" opacity="0.85"/>
<text x="200" y="346" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Wallet &amp; Coin Purse</text>
</svg>'''

def gen_handbag():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#ffebee" width="400" height="400" rx="20"/>
<!-- bag body -->
<path d="M118 178 Q118 118 200 108 Q282 118 282 178 L282 310 Q282 350 242 350 L158 350 Q118 350 118 310 Z" fill="#ff3d7f" stroke="#b71c1c" stroke-width="4"/>
<!-- bag opening -->
<path d="M118 178 Q200 168 282 178" fill="none" stroke="#b71c1c" stroke-width="3"/>
<!-- chain strap -->
<path d="M138 178 Q108 118 138 68 Q168 28 200 48 Q232 28 262 68 Q292 118 262 178" fill="none" stroke="#d4a8d8" stroke-width="6" stroke-linecap="round"/>
<!-- kitty face on bag -->
<ellipse cx="200" cy="228" rx="38" ry="34" fill="white" stroke="#ffb3d1" stroke-width="2.5"/>
<ellipse cx="187" cy="222" rx="5" ry="6" fill="#1a1a1a"/>
<ellipse cx="213" cy="222" rx="5" ry="6" fill="#1a1a1a"/>
<ellipse cx="200" cy="232" rx="4" ry="3" fill="#ff6b9d"/>
<!-- metal kitty charm -->
<circle cx="260" cy="178" r="13" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2"/>
<ellipse cx="256" cy="176" rx="2" ry="2.5" fill="#1a1a1a" opacity="0.6"/>
<ellipse cx="264" cy="176" rx="2" ry="2.5" fill="#1a1a1a" opacity="0.6"/>
<rect x="140" y="348" width="120" height="26" rx="13" fill="#b71c1c" opacity="0.85"/>
<text x="200" y="366" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="white">Handbag Pink</text>
</svg>'''

def gen_lunchbag():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect fill="#fff0f7" width="400" height="400" rx="20"/>
<!-- lunch bag body -->
<rect x="78" y="108" width="244" height="204" rx="24" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- insulated lining -->
<rect x="78" y="108" width="244" height="48" rx="24 24 0 0" fill="#ffb3d1" opacity="0.5"/>
<!-- handle -->
<path d="M168 108 Q200 68 232 108" stroke="#ff6b9d" stroke-width="8" fill="none" stroke-linecap="round"/>
<!-- kitty face on bag -->
<ellipse cx="200" cy="198" rx="44" ry="40" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="2.5"/>
<ellipse cx="187" cy="192" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="213" cy="192" rx="5.5" ry="6.5" fill="#1a1a1a"/>
<ellipse cx="200" cy="202" rx="4" ry="3" fill="#ff6b9d"/>
<!-- small bow -->
<path d="M212 184 L222 178 L220 184 L222 190 L212 186 Z" fill="#ff3d7f"/>
<circle cx="212" cy="184" r="4" fill="#ff3d7f"/>
<!-- 4h label -->
<rect x="148" y="338" width="104" height="26" rx="13" fill="#ff3d7f" opacity="0.85"/>
<text x="200" y="356" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="white">4H Insulation</text>
</svg>'''

# Generate remaining 21 SVGs
remaining = [
    ('prod-rainbow.svg', gen_rainbow),
    ('prod-bow.svg', gen_bow),
    ('prod-necklace.svg', gen_necklace),
    ('prod-bracelet.svg', gen_bracelet),
    ('prod-earring.svg', gen_earring),
    ('prod-notebook.svg', gen_notebook),
    ('prod-pencilcase.svg', gen_pencilcase),
    ('prod-highlighter.svg', gen_highlighter),
    ('prod-stickynote.svg', gen_stickynote),
    ('prod-mug.svg', gen_mug),
    ('prod-pillow.svg', gen_pillow),
    ('prod-bath.svg', gen_bath),
    ('prod-candle.svg', gen_candle),
    ('prod-hoodie.svg', gen_hoodie),
    ('prod-sleepwear.svg', gen_sleepwear),
    ('prod-cap.svg', gen_cap),
    ('prod-tshirt.svg', gen_tshirt),
    ('prod-backpack.svg', gen_backpack),
    ('prod-wallet.svg', gen_wallet),
    ('prod-handbag.svg', gen_handbag),
    ('prod-lunchbag.svg', gen_lunchbag),
]

for fname, genfunc in remaining:
    path = os.path.join(OUT, fname)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(genfunc())
    print("  OK: " + fname)

print("")
print("All 24 product SVGs generated!")
print("Files saved to: " + OUT)

# ============================================================
# Now update the HTML file to use local image files
# ============================================================
print("")
print("Updating HTML file...")

with open(HTML, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Replace the KT object with local image paths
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

kt_start = content.find('const KT = {')
if kt_start != -1:
    brace = 0
    end_idx = None
    for i in range(kt_start + len('const KT = {'), len(content)):
        if content[i] == '{':
            brace += 1
        elif content[i] == '}':
            brace -= 1
            if brace < 0:
                end_idx = i + 1
                if end_idx < len(content) and content[end_idx] == ';':
                    end_idx += 1
                break
    if end_idx is not None:
        content = content[:kt_start] + kt_new + content[end_idx:]
        print("  KT object updated with local SVG images.")
    else:
        print("  WARNING: Could not find end of KT object!")
else:
    print("  WARNING: KT object not found!")

# 2. Replace SVG rendering with <img> tags in all render locations
replacements = [
    (
        '<div class="w-36 h-36 flex items-center justify-center">${KT[p.svgKey] || KT.classic}</div>',
        '<div class="w-36 h-36 flex items-center justify-center overflow-hidden rounded-xl"><img src="${KT[p.svgKey] || KT.classic}" alt="${p.name}" class="w-full h-full object-cover"/></div>'
    ),
    (
        '<div class="w-14 h-14 rounded-xl flex items-center justify-center flex-shrink-0" style="background:linear-gradient(135deg,#FFE4F0,#FFF0F7);">${KT[item.svgKey] || KT.classic}</div>',
        '<div class="w-14 h-14 rounded-xl flex items-center justify-center flex-shrink-0 overflow-hidden"><img src="${KT[item.svgKey] || KT.classic}" alt="${item.name}" class="w-full h-full object-cover"/></div>'
    ),
    (
        '<div class="w-52 h-52">${KT[p.svgKey] || KT.classic}</div>',
        '<div class="w-52 h-52 overflow-hidden rounded-2xl"><img src="${KT[p.svgKey] || KT.classic}" alt="${p.name}" class="w-full h-full object-cover"/></div>'
    ),
]

for old, new in replacements:
    if old in content:
        content = content.replace(old, new)
        print("  Image tag updated: " + old[:40] + "...")
    else:
        print("  NOTE: Pattern not found: " + old[:40] + "...")

# 3. Add image error fallback JS
fallback = '''
  // Image error fallback - replace broken images with kitty placeholder
  document.addEventListener('error', function(e) {
    if (e.target && e.target.tagName === 'IMG' && e.target.src.includes('img/prod-')) {
      e.target.src = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect fill="%23FFE4F0" width="200" height="200" rx="16"/><text x="50%" y="54%" dominant-baseline="middle" text-anchor="middle" font-size="72">&#x1F431;</text></svg>');
    }
  }, true);
'''

script_end = content.find('</script>')
if script_end != -1:
    content = content[:script_end] + fallback + '\n' + content[script_end:]
    print("  Image fallback JS added.")
else:
    print("  WARNING: </script> not found!")

# Write updated HTML
with open(HTML, 'w', encoding='utf-8') as f:
    f.write(content)

print("")
print("HTML file updated successfully!")
print("All product images now use local SVG files in img/ directory.")
print("Total images: 24 product SVGs generated.")
