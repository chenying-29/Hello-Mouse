import os

OUT = r'C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\img'
os.makedirs(OUT, exist_ok=True)

def save(filename, svg_content):
    path = os.path.join(OUT, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(svg_content)
    print(f'  ✓ {filename}')

# ============================================================
# 1. 经典白色毛绒玩具 30cm
# ============================================================
save('classic.jpg.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#ffd6e5"/>
  </radialGradient>
  <radialGradient id="face" cx="50%" cy="45%" r="55%">
    <stop offset="0%" stop-color="#ffffff"/>
    <stop offset="100%" stop-color="#fff0f7"/>
  </radialGradient>
</defs>
<rect fill="url(#bg)" width="400" height="400" rx="24"/>
<!-- 展示台 -->
<ellipse cx="200" cy="365" rx="120" ry="14" fill="#f8bbd9" opacity="0.4"/>
<!-- 身体 -->
<ellipse cx="200" cy="295" rx="88" ry="65" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<!-- 裙子蝴蝶结 -->
<path d="M168 268 Q200 254 232 268" stroke="#ff6b9d" stroke-width="5" fill="none" stroke-linecap="round"/>
<circle cx="200" cy="264" r="7" fill="#ff3d7f"/>
<!-- 左手 -->
<path d="M118 278 Q92 258 98 238" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
<!-- 右手 -->
<path d="M282 278 Q308 258 302 238" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
<!-- 左脚 -->
<ellipse cx="168" cy="352" rx="30" ry="20" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<!-- 右脚 -->
<ellipse cx="232" cy="352" rx="30" ry="20" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<!-- 头部 -->
<ellipse cx="200" cy="178" rx="96" ry="88" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<!-- 左耳 -->
<ellipse cx="120" cy="90" rx="28" ry="34" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="120" cy="90" rx="14" ry="18" fill="#ffb3d1"/>
<!-- 右耳 -->
<ellipse cx="280" cy="90" rx="28" ry="34" fill="url(#face)" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="280" cy="90" rx="14" ry="18" fill="#ffb3d1"/>
<!-- 左眼 -->
<ellipse cx="170" cy="170" rx="13" ry="15" fill="#1a1a1a"/>
<ellipse cx="175" cy="164" rx="4.5" ry="5.5" fill="white"/>
<!-- 右眼 -->
<ellipse cx="230" cy="170" rx="13" ry="15" fill="#1a1a1a"/>
<ellipse cx="235" cy="164" rx="4.5" ry="5.5" fill="white"/>
<!-- 鼻子 -->
<ellipse cx="200" cy="194" rx="10" ry="7.5" fill="#ff6b9d"/>
<!-- 嘴 -->
<path d="M184 202 Q200 215 216 202" stroke="#ff6b9d" stroke-width="3" fill="none" stroke-linecap="round"/>
<!-- 左胡须 -->
<line x1="58" y1="186" x2="164" y2="190" stroke="#e8b8c8" stroke-width="2.5" stroke-linecap="round"/>
<line x1="58" y1="200" x2="164" y2="200" stroke="#e8b8c8" stroke-width="2.5" stroke-linecap="round"/>
<!-- 右胡须 -->
<line x1="236" y1="190" x2="342" y2="186" stroke="#e8b8c8" stroke-width="2.5" stroke-linecap="round"/>
<line x1="236" y1="200" x2="342" y2="200" stroke="#e8b8c8" stroke-width="2.5" stroke-linecap="round"/>
<!-- 大红色蝴蝶结（头顶） -->
<path d="M220 108 L268 78 L258 108 L268 138 L220 120 Z" fill="#ff3d7f" stroke="#ff1744" stroke-width="2"/>
<path d="M220 108 L172 78 L182 108 L172 138 L220 120 Z" fill="#ff1744" stroke="#ff3d7f" stroke-width="2"/>
<circle cx="220" cy="108" r="12" fill="#ff3d7f" stroke="#ff1744" stroke-width="2"/>
<!-- 标签文字 -->
<text x="200" y="393" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#b0417a">Hello Kitty 经典毛绒玩具 30cm</text>
</svg>''')

# ============================================================
# 2. 睡衣款玩偶 45cm
# ============================================================
save('pajama.jpg.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg2" cx="50%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#ffb3d1"/>
  </radialGradient>
</defs>
<rect fill="url(#bg2)" width="400" height="400" rx="24"/>
<ellipse cx="200" cy="368" rx="110" ry="12" fill="#f48fb1" opacity="0.3"/>
<!-- 睡衣身体（粉色） -->
<ellipse cx="200" cy="300" rx="95" ry="72" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- 睡衣星星图案 -->
<text x="162" y="296" font-size="24" fill="#ff3d7f" font-family="Arial">★</text>
<text x="210" y="312" font-size="18" fill="#ff1744">★</text>
<text x="180" y="284" font-size="14" fill="#ff3d7f">★</text>
<text x="230" y="290" font-size="11" fill="#ff6b9d">★</text>
<!-- 睡帽 -->
<path d="M122 148 Q200 30 278 140" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<circle cx="278" cy="140" r="14" fill="white" stroke="#ff6b9d" stroke-width="2"/>
<!-- 左脚 -->
<ellipse cx="165" cy="358" rx="32" ry="18" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- 右脚 -->
<ellipse cx="235" cy="358" rx="32" ry="18" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
<!-- 头部 -->
<ellipse cx="200" cy="178" rx="96" ry="88" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- 耳朵 -->
<ellipse cx="120" cy="90" rx="28" ry="34" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="120" cy="90" rx="14" ry="18" fill="#ffb3d1"/>
<ellipse cx="280" cy="90" rx="28" ry="34" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="280" cy="90" rx="14" ry="18" fill="#ffb3d1"/>
<!-- 睡眼（半闭） -->
<path d="M148 168 Q170 150 192 168" stroke="#1a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M208 168 Q230 150 252 168" stroke="#1a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>
<!-- 鼻子 -->
<ellipse cx="200" cy="194" rx="10" ry="7.5" fill="#ff6b9d"/>
<!-- 小蝴蝶结 -->
<path d="M216 126 L238 110 L232 126 L238 142 L216 132 Z" fill="#ff3d7f"/>
<path d="M216 126 L194 110 L200 126 L194 142 L216 132 Z" fill="#ff1744"/>
<circle cx="216" cy="126" r="7" fill="#ff3d7f"/>
<!-- Zzz气泡 -->
<text x="300" y="128" font-size="28" fill="#ff6b9d" font-family="Arial" font-weight="bold" opacity="0.7">z</text>
<text x="320" y="100" font-size="18" fill="#ffb3d1" font-family="Arial" font-weight="bold" opacity="0.6">z</text>
<!-- 左手 -->
<path d="M118 282 Q90 262 96 242" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
<!-- 右手 -->
<path d="M282 282 Q310 262 304 242" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
<text x="200" y="393" text-anchor="middle" font-family="Arial" font-size="14" fill="#b0417a">Hello Kitty 睡衣款玩偶 45cm</text>
</svg>''')

# ============================================================
# 3. 圣诞限定版毛绒 25cm
# ============================================================
save('xmas.jpg.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg3" cx="50%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#ffebee"/>
    <stop offset="100%" stop-color="#ffcdd2"/>
  </radialGradient>
</defs>
<rect fill="url(#bg3)" width="400" height="400" rx="24"/>
<!-- 雪花装饰 -->
<text x="50" y="50" font-size="22" fill="#90caf9" opacity="0.7">❄</text>
<text x="340" y="75" font-size="18" fill="#90caf9" opacity="0.7">❄</text>
<text x="30" y="340" font-size="20" fill="#90caf9" opacity="0.7">❄</text>
<text x="360" y="320" font-size="16" fill="#90caf9" opacity="0.7">❄</text>
<ellipse cx="200" cy="368" rx="110" ry="12" fill="#ef9a9a" opacity="0.4"/>
<!-- 圣诞红色身体 -->
<ellipse cx="200" cy="298" rx="95" ry="70" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
<!-- 白色毛皮边缘 -->
<rect x="112" y="290" width="176" height="20" rx="10" fill="white" stroke="#eee" stroke-width="1"/>
<!-- 黑色腰带 -->
<rect x="168" y="304" width="64" height="12" rx="4" fill="#1a1a1a"/>
<rect x="188" y="300" width="24" height="20" rx="3" fill="#ffd700"/>
<!-- 左脚 -->
<ellipse cx="165" cy="358" rx="30" ry="18" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
<!-- 右脚 -->
<ellipse cx="235" cy="358" rx="30" ry="18" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
<!-- 圣诞帽 -->
<path d="M106 152 L200 25 L294 152 Z" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
<rect x="102" y="144" width="196" height="22" rx="11" fill="white"/>
<circle cx="200" cy="38" r="16" fill="white"/>
<!-- 头部 -->
<ellipse cx="200" cy="178" rx="96" ry="88" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- 耳朵 -->
<ellipse cx="120" cy="90" rx="28" ry="34" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="120" cy="90" rx="14" ry="18" fill="#ffb3d1"/>
<ellipse cx="280" cy="90" rx="28" ry="34" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="280" cy="90" rx="14" ry="18" fill="#ffb3d1"/>
<!-- 眼睛 -->
<ellipse cx="170" cy="170" rx="13" ry="15" fill="#1a1a1a"/>
<ellipse cx="175" cy="164" rx="4.5" ry="5.5" fill="white"/>
<ellipse cx="230" cy="170" rx="13" ry="15" fill="#1a1a1a"/>
<ellipse cx="235" cy="164" rx="4.5" ry="5.5" fill="white"/>
<!-- 鼻子 -->
<ellipse cx="200" cy="194" rx="10" ry="7.5" fill="#ff6b9d"/>
<!-- 礼物盒 -->
<rect x="158" y="268" width="44" height="36" rx="4" fill="#ffd700" stroke="#ffa000" stroke-width="3"/>
<rect x="176" y="268" width="8" height="36" fill="#ff3d7f"/>
<line x1="158" y1="286" x2="202" y2="286" stroke="#ff3d7f" stroke-width="4"/>
<path d="M180 262 L168 274 L180 270 L192 274 Z" fill="#ff3d7f"/>
<!-- 左手 -->
<path d="M118 280 Q96 262 100 244" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
<!-- 右手 -->
<path d="M282 280 Q304 262 300 244" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
<text x="200" y="393" text-anchor="middle" font-family="Arial" font-size="14" fill="#b71c1c">Hello Kitty 圣诞限定版 25cm</text>
</svg>''')

# ============================================================
# 4. 彩虹系列超萌5件套
# ============================================================
save('rainbow.jpg.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg4" cx="50%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#fce4ec"/>
    <stop offset="100%" stop-color="#f8bbd9"/>
  </radialGradient>
</defs>
<rect fill="url(#bg4)" width="400" height="400" rx="24"/>
<!-- 彩虹弧线 -->
<path d="M18 290 Q110 -30 382 290" stroke="#ff0000" stroke-width="12" fill="none" opacity="0.6"/>
<path d="M28 290 Q112 -10 372 290" stroke="#ff8800" stroke-width="12" fill="none" opacity="0.6"/>
<path d="M38 290 Q114 10 362 290" stroke="#ffff00" stroke-width="12" fill="none" opacity="0.6"/>
<path d="M48 290 Q116 30 352 290" stroke="#00c853" stroke-width="12" fill="none" opacity="0.6"/>
<path d="M58 290 Q118 50 342 290" stroke="#2979ff" stroke-width="12" fill="none" opacity="0.6"/>
<path d="M68 290 Q120 70 332 290" stroke="#aa00ff" stroke-width="12" fill="none" opacity="0.6"/>
<!-- 云朵 -->
<ellipse cx="62" cy="290" rx="36" ry="22" fill="white" opacity="0.9"/>
<ellipse cx="338" cy="290" rx="36" ry="22" fill="white" opacity="0.9"/>
<!-- 5只小Kitty代表套装 -->
<!-- 粉色Kitty -->
<g transform="translate(62,210) scale(0.4)">
  <ellipse cx="200" cy="175" rx="105" ry="95" fill="white" stroke="#ffb3d1" stroke-width="10"/>
  <ellipse cx="115" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="8"/>
  <ellipse cx="115" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <ellipse cx="285" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="8"/>
  <ellipse cx="285" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
</g>
<!-- 蓝色Kitty -->
<g transform="translate(158,210) scale(0.4)">
  <ellipse cx="200" cy="175" rx="105" ry="95" fill="#e3f2fd" stroke="#90caf9" stroke-width="10"/>
  <ellipse cx="285" cy="88" rx="16" ry="20" fill="#90caf9"/>
  <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#64b5f6"/>
</g>
<!-- 黄色Kitty -->
<g transform="translate(254,210) scale(0.4)">
  <ellipse cx="200" cy="175" rx="105" ry="95" fill="#fffde7" stroke="#fff176" stroke-width="10"/>
  <ellipse cx="285" cy="88" rx="16" ry="20" fill="#fff176"/>
  <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#fdd835"/>
</g>
<!-- 紫色Kitty -->
<g transform="translate(106,290) scale(0.32)">
  <ellipse cx="200" cy="175" rx="105" ry="95" fill="#f3e5f5" stroke="#ce93d8" stroke-width="10"/>
  <ellipse cx="285" cy="88" rx="16" ry="20" fill="#ce93d8"/>
  <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ce93d8"/>
</g>
<!-- 绿色Kitty -->
<g transform="translate(230,290) scale(0.32)">
  <ellipse cx="200" cy="175" rx="105" ry="95" fill="#e8f5e9" stroke="#81c784" stroke-width="10"/>
  <ellipse cx="285" cy="88" rx="16" ry="20" fill="#81c784"/>
  <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#81c784"/>
</g>
<!-- ✦装饰 -->
<text x="20" y="180" font-size="26" fill="#ffd700" opacity="0.8">✦</text>
<text x="360" y="170" font-size="20" fill="#ff6b9d" opacity="0.7">✦</text>
<text x="370" y="290" font-size="16" fill="#ffd700" opacity="0.6">✦</text>
<text x="200" y="393" text-anchor="middle" font-family="Arial" font-size="14" fill="#7b0035">Hello Kitty 彩虹系列 5件套</text>
</svg>''')

# ============================================================
# 5. 蝴蝶结发箍
# ============================================================
save('bow.jpg.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg5" cx="50%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#fff0f7"/>
    <stop offset="100%" stop-color="#fce4ec"/>
  </radialGradient>
</defs>
<rect fill="url(#bg5)" width="400" height="400" rx="24"/>
<!-- 背景圆圈装饰 -->
<circle cx="70" cy="70" r="45" fill="#ffb3d1" opacity="0.12"/>
<circle cx="330" cy="90" r="38" fill="#ff6b9d" opacity="0.1"/>
<circle cx="320" cy="330" r="50" fill="#ffb3d1" opacity="0.1"/>
<!-- 发箍圈 -->
<ellipse cx="200" cy="240" rx="140" ry="155" fill="none" stroke="#ff3d7f" stroke-width="18" stroke-linecap="round"/>
<!-- 大蝴蝶结在发箍上 -->
<path d="M188 138 L134 98 L142 138 L134 178 L188 156 Z" fill="#ff3d7f" stroke="#ff1744" stroke-width="3"/>
<path d="M188 138 L242 98 L234 138 L242 178 L188 156 Z" fill="#ff1744" stroke="#ff3d7f" stroke-width="3"/>
<circle cx="188" cy="138" r="16" fill="#ff3d7f" stroke="#ff1744" stroke-width="3"/>
<!-- Hello Kitty 头部（发箍中心装饰） -->
<ellipse cx="188" cy="198" rx="52" ry="48" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="168" cy="178" rx="16" ry="20" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<ellipse cx="168" cy="178" rx="8" ry="10" fill="#ffb3d1"/>
<ellipse cx="208" cy="178" rx="16" ry="20" fill="white" stroke="#ffb3d1" stroke-width="3"/>
<ellipse cx="208" cy="178" rx="8" ry="10" fill="#ffb3d1"/>
<ellipse cx="178" cy="192" rx="7" ry="8" fill="#1a1a1a"/>
<ellipse cx="198" cy="192" rx="7" ry="8" fill="#1a1a1a"/>
<ellipse cx="188" cy="202" rx="5.5" ry="4" fill="#ff6b9d"/>
<!-- 腮红 -->
<ellipse cx="162" cy="200" rx="12" ry="8" fill="#ffb3d1" opacity="0.45"/>
<ellipse cx="214" cy="200" rx="12" ry="8" fill="#ffb3d1" opacity="0.45"/>
<!-- ✦装饰 -->
<text x="28" y="130" font-size="28" fill="#ffd700" opacity="0.7">✦</text>
<text x="338" y="128" font-size="22" fill="#ff6b9d" opacity="0.6">✦</text>
<text x="340" y="310" font-size="18" fill="#ffd700" opacity="0.5">✦</text>
<text x="200" y="393" text-anchor="middle" font-family="Arial" font-size="14" fill="#7b0035">Hello Kitty 蝴蝶结发箍</text>
</svg>''')

# ============================================================
# 6. 珍珠项链套装
# ============================================================
save('necklace.jpg.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg6" cx="50%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#f3e5f5"/>
    <stop offset="100%" stop-color="#e8d5f5"/>
  </radialGradient>
</defs>
<rect fill="url(#bg6)" width="400" height="400" rx="24"/>
<!-- 项链弧线（珍珠串） -->
<path d="M118 310 Q200 272 282 310" stroke="#e8d5f5" stroke-width="4" fill="none" stroke-linecap="round"/>
<!-- 珍珠 -->
<circle cx="126" cy="308" r="8" fill="white" stroke="#e8d5f5" stroke-width="2"/>
<circle cx="146" cy="298" r="8" fill="white" stroke="#e8d5f5" stroke-width="2"/>
<circle cx="166" cy="292" r="9" fill="white" stroke="#e8d5f5" stroke-width="2"/>
<circle cx="186" cy="288" r="9" fill="white" stroke="#e8d5f5" stroke-width="2"/>
<!-- Kitty吊坠（中心） -->
<circle cx="200" cy="286" r="16" fill="#ff6b9d" stroke="#ff3d7f" stroke-width="3"/>
<ellipse cx="194" cy="282" rx="2.5" ry="3" fill="white"/>
<ellipse cx="206" cy="282" rx="2.5" ry="3" fill="white"/>
<ellipse cx="200" cy="288" rx="2.5" ry="1.8" fill="white"/>
<circle cx="206" cy="298" r="9" fill="white" stroke="#e8d5f5" stroke-width="2"/>
<circle cx="226" cy="292" r="9" fill="white" stroke="#e8d5f5" stroke-width="2"/>
<circle cx="246" cy="298" r="8" fill="white" stroke="#e8d5f5" stroke-width="2"/>
<circle cx="266" cy="308" r="8" fill="white" stroke="#e8d5f5" stroke-width="2"/>
<!-- 项链链条到吊坠 -->
<line x1="186" y1="288" x2="184" y2="278" stroke="#d4a8d8" stroke-width="4"/>
<line x1="214" y1="288" x2="216" y2="278" stroke="#d4a8d8" stroke-width="4"/>
<!-- 头部 -->
<ellipse cx="200" cy="198" rx="96" ry="88" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<!-- 耳朵 -->
<ellipse cx="120" cy="110" rx="28" ry="34" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="120" cy="110" rx="14" ry="18" fill="#ffb3d1"/>
<ellipse cx="280" cy="110" rx="28" ry="34" fill="white" stroke="#ffb3d1" stroke-width="4"/>
<ellipse cx="280" cy="110" rx="14" ry="18" fill="#ffb3d1"/>
<!-- 眼睛 -->
<ellipse cx="168" cy="190" rx="13" ry="15" fill="#1a1a1a"/>
<ellipse cx="173" cy="184" rx="4.5" ry="5.5" fill="white"/>
<ellipse cx="232" cy="190" rx="13" ry="15" fill="#1a1a1a"/>
<ellipse cx="237" cy="184" rx="4.5" ry="5.5" fill="white"/>
<!-- 鼻子 -->
<ellipse cx="200" cy="212" rx="11" ry="8" fill="#ff6b9d"/>
<!-- 腮红 -->
<ellipse cx="140" cy="210" rx="22" ry="14" fill="#ffb3d1" opacity="0.45"/>
<ellipse cx="260" cy="210" rx="22" ry="14" fill="#ffb3d1" opacity="0.45"/>
<!-- 淡紫色蝴蝶结 -->
<path d="M218 136 L256 110 L248 136 L256 162 L218 146 Z" fill="#e8d5f5" stroke="#ce93d8" stroke-width="3"/>
<path d="M218 136 L180 110 L188 136 L180 162 L218 146 Z" fill="#c8a8e0" stroke="#ce93d8" stroke-width="3"/>
<circle cx="218" cy="136" r="11" fill="#e8d5f5" stroke="#ce93d8" stroke-width="3"/>
<!-- 左手（拿项链） -->
<path d="M108 272 Q88 252 92 232" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
<!-- 闪光 -->
<text x="30" y="80" font-size="22" fill="#ffd700" opacity="0.7">✦</text>
<text x="340" y="78" font-size="18" fill="#ce93d8" opacity="0.6">✦</text>
<text x="200" y="393" text-anchor="middle" font-family="Arial" font-size="14" fill="#7b0035">Hello Kitty 珍珠项链套装</text>
</svg>''')

# ============================================================
# 7. 水晶手链套组3件
# ============================================================
save('bracelet.jpg.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <radialGradient id="bg7" cx="50%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#e8d5f5"/>
    <stop offset="100%" stop-color="#f3e5f5"/>
  </radialGradient>
</defs>
<rect fill="url(#bg7)" width="400" height="400" rx="24"/>
<!-- 手链1 - 粉色 -->
<circle cx="200" cy="155" r="82" fill="none" stroke="#ffb3d1" stroke-width="20" stroke-linecap="round"/>
<circle cx="200" cy="155" r="82" fill="none" stroke="#ff6b9d" stroke-width="7" stroke-dasharray="12 28" opacity="0.6"/>
<!-- 手链1 Kitty挂件 -->
<circle cx="282" cy="155" r="18" fill="#ff6b9d" stroke="#ff3d7f" stroke-width="3"/>
<ellipse cx="276" cy="150" rx="3" ry="3.5" fill="white"/>
<ellipse cx="288" cy="150" rx="3" ry="3.5" fill="white"/>
<ellipse cx="282" cy="156" rx="2.5" ry="1.8" fill="white"/>
<!-- 手链2 - 紫色 -->
<circle cx="200" cy="270" r="82" fill="none" stroke="#e8d5f5" stroke-width="20" stroke-linecap="round"/>
<circle cx="200" cy="270" r="82" fill="none" stroke="#ce93d8" stroke-width="7" stroke-dasharray="12 28" opacity="0.6"/>
<!-- 手链2 Kitty挂件 -->
<circle cx="282" cy="270" r="18" fill="#ce93d8" stroke="#ab47bc" stroke-width="3"/>
<ellipse cx="276" cy="265" rx="3" ry="3.5" fill="white"/>
<ellipse cx="288" cy="265" rx="3" ry="3.5" fill="white"/>
<ellipse cx="282" cy="271" rx="2.5" ry="1.8" fill="white"/>
<!-- 手链3 - 蓝色 -->
<circle cx="200" cy="385" r="82" fill="none" stroke="#b8e8ff" stroke-width="20" stroke-linecap="round"/>
<circle cx="200" cy="15" r="82" fill="none" stroke="#64b5f6" stroke-width="7" stroke-dasharray="12 28" opacity="0.6" transform="rotate(180 200 15)"/>
<!-- 手链3 Kitty挂件（顶部） -->
<circle cx="282" cy="15" r="18" fill="#64b5f6" stroke="#42a5f5" stroke-width="3"/>
<ellipse cx="276" cy="19" rx="3" ry="3.5" fill="white"/>
<ellipse cx="288" cy="19" rx="3" ry="3.5" fill="white"/>
<ellipse cx="282" cy="13" rx="2.5" ry="1.8" fill="white"/>
<!-- ✦装饰 -->
<text x="30" y="80" font-size="22" fill="#ffd700" opacity="0.7">✦</text>
<text x="335" y="78" font-size="18" fill="#ce93d8" opacity="0.6">✦</text>
<text x="200" y="393" text-anchor="middle" font-family="Arial" font-size="14" fill="#7b0035">Hello Kitty 水晶手链 3件套</text>
</svg>''')

print(f'\n全部完成！图片已保存到: {OUT}')
print('共生成 7 张高质量产品图片（SVG格式，浏览器完全兼容）')
