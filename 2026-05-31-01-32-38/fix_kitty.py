import re

FILE = r"C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\index.html"

with open(FILE, 'r', encoding='utf-8') as f:
    content = f.read()

# ============================================================
# STEP 1: Fix corrupted CSS - close </style> before </head>
# The <style> at line 69 never got closed; </style> at line 557 is too late.
# Insert </style> right before </head>
# ============================================================
# Find the bogus line inside <style> that has </head>
# We need to insert </style> before the </head> that appears inside the <style> block
idx = content.find('@keyframes bowSpin')
if idx != -1:
    # Find the line with bowSpin and add closing </style> after it
    end_of_line = content.find('\n', idx)
    if end_of_line == -1:
        end_of_line = len(content)
    # Now find </head> after this
    head_idx = content.find('</head>', end_of_line)
    if head_idx != -1:
        # Insert </style> before </head>
        content = content[:head_idx] + '    </style>\n' + content[head_idx:]

# Also remove the duplicate <style>...</style> block near line 555 (marquee animation)
# That CSS is now in the main block
marquee_block = '\n<style>\n@keyframes marquee { 0% { transform: translateX(0); } 100% { transform: translateX(-50%); } }\n</style>'
if marquee_block in content:
    content = content.replace(marquee_block, '')

# Also check for the marquee animation and add it to main CSS if missing
if '@keyframes marquee' not in content:
    # We'll add it later in the CSS section

# ============================================================
# STEP 2: Add missing CSS rules (append to the <style> block)
# ============================================================
# Find the main </style> tag (the one we just inserted before </head>)
# Insert new CSS rules before it

NEW_CSS = """

    /* ===== Kitty Flavor Additions ===== */
    /* bow-spin-slow animation */
    .bow-spin-slow { animation: bowSpin 6s linear infinite; }
    @keyframes bowSpin { 0%{transform:rotate(0deg);} 100%{transform:rotate(360deg);} }

    /* Star rating helpers */
    .star-filled { color: #FFD700; }
    .star-empty  { color: #FFD700; opacity: 0.25; }

    /* Kitty pattern background */
    .kitty-pattern-bg {
      background-color: #FFF8E7;
      background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='80'%3E%3Cellipse cx='40' cy='44' rx='18' ry='17' fill='%23FFB3D1' opacity='0.06'/%3E%3Cellipse cx='32' cy='32' rx='6' ry='7' fill='%23FFB3D1' opacity='0.06'/%3E%3Cellipse cx='48' cy='32' rx='6' ry='7' fill='%23FFB3D1' opacity='0.06'/%3E%3C/svg%3E");
      background-size: 80px 80px;
    }

    /* Heart trail particles */
    @keyframes heartTrail {
      0%   { opacity:0.8; transform: translateY(0) scale(1); }
      100% { opacity:0; transform: translateY(-60px) scale(0.3); }
    }
    .heart-trail-particle {
      position: absolute;
      animation: heartTrail 1.8s ease-out forwards;
      pointer-events: none;
    }

    /* Floating Kitty faces decoration */
    .kitty-float-deco {
      position: absolute;
      opacity: 0.07;
      pointer-events: none;
      animation: floatKitty 7s ease-in-out infinite;
    }

    /* Kitty face divider for sections */
    .kitty-divider {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      margin: 24px 0;
    }
    .kitty-divider::before,
    .kitty-divider::after {
      content: '';
      flex: 1;
      height: 2px;
      background: linear-gradient(90deg, transparent, #FFB3D1, transparent);
    }
    .kitty-divider svg { flex-shrink: 0; }

    /* ===== Login / Register Modal ===== */
    #login-overlay {
      position: fixed; inset: 0; z-index: 9998;
      background: rgba(0,0,0,0.55);
      display: flex; align-items: center; justify-content: center;
      opacity: 0; pointer-events: none;
      transition: opacity 0.35s ease;
    }
    #login-overlay.open { opacity: 1; pointer-events: all; }

    #login-box {
      background: white;
      border-radius: 24px;
      width: 440px; max-width: 92vw;
      max-height: 90vh; overflow-y: auto;
      padding: 40px 36px 32px;
      position: relative;
      transform: scale(0.9) translateY(20px);
      transition: transform 0.35s cubic-bezier(0.34,1.56,0.64,1);
      box-shadow: 0 24px 80px rgba(255,61,127,0.25);
    }
    #login-overlay.open #login-box { transform: scale(1) translateY(0); }

    .login-close-btn {
      position: absolute; top: 16px; right: 20px;
      background: none; border: none;
      font-size: 22px; cursor: pointer; color: #CCAAB8;
      transition: color 0.2s;
    }
    .login-close-btn:hover { color: #FF3D7F; }

    /* Auth tabs */
    .auth-tab {
      flex: 1; padding: 10px 0;
      font-weight: 700; font-size: 15px;
      cursor: pointer; border: none; background: none;
      color: #CCAAB8; border-bottom: 3px solid transparent;
      transition: all 0.2s;
    }
    .auth-tab.active { color: #FF3D7F; border-bottom-color: #FF3D7F; }

    /* Kitty-themed input */
    .kitty-input {
      width: 100%; padding: 12px 16px;
      border: 2px solid #FFD6E5; border-radius: 14px;
      font-size: 14px; font-family: 'Nunito Sans', sans-serif;
      outline: none; transition: border-color 0.2s;
      background: #FFF8FB;
    }
    .kitty-input:focus { border-color: #FF6B9D; background: white; }
    .kitty-input::placeholder { color: #CC99AA; }

    /* Login submit button */
    .login-submit-btn {
      width: 100%; padding: 13px 0;
      border: none; border-radius: 14px;
      font-size: 15px; font-weight: 800;
      font-family: 'Nunito', sans-serif;
      color: white; cursor: pointer;
      background: linear-gradient(135deg, #FF3D7F, #FF6B9D);
      transition: transform 0.15s, box-shadow 0.15s;
      box-shadow: 0 4px 20px rgba(255,61,127,0.3);
    }
    .login-submit-btn:hover { transform: scale(1.03); box-shadow: 0 6px 28px rgba(255,61,127,0.4); }
    .login-submit-btn:active { transform: scale(0.97); }

    /* Social login buttons */
    .social-btn {
      flex: 1; padding: 10px 0;
      border: 2px solid #FFD6E5; border-radius: 14px;
      background: white; cursor: pointer;
      font-size: 13px; font-weight: 700;
      color: #7B0035; transition: all 0.2s;
      display: flex; align-items: center; justify-content: center; gap: 6px;
    }
    .social-btn:hover { border-color: #FF6B9D; background: #FFF0F7; transform: scale(1.03); }

    /* User button in navbar */
    .user-btn {
      width: 36px; height: 36px; border-radius: 50%;
      border: 2px solid #FFB3D1; background: #FFF0F7;
      cursor: pointer; display: flex; align-items: center; justify-content: center;
      transition: border-color 0.2s, background 0.2s;
      overflow: hidden;
    }
    .user-btn:hover { border-color: #FF6B9D; background: #FFE4F0; }
    .user-btn svg { width: 18px; height: 18px; color: #FF6B9D; }

    /* User dropdown */
    #user-dropdown {
      position: absolute; top: calc(100% + 8px); right: 0;
      background: white; border-radius: 16px;
      min-width: 180px; padding: 6px 0;
      box-shadow: 0 8px 40px rgba(255,107,157,0.2);
      opacity: 0; pointer-events: none;
      transform: translateY(-8px);
      transition: all 0.2s ease;
      z-index: 100;
    }
    #user-dropdown.open { opacity: 1; pointer-events: all; transform: translateY(0); }
    .dropdown-item {
      display: flex; align-items: center; gap: 8px;
      padding: 10px 18px; font-size: 13px; font-weight: 600;
      color: #7B0035; cursor: pointer; border: none; background: none; width: 100%;
      text-align: left; transition: background 0.15s;
    }
    .dropdown-item:hover { background: #FFF0F7; }
    .dropdown-item svg { width: 16px; height: 16px; color: #FF6B9D; flex-shrink: 0; }
    .dropdown-divider { height: 1px; background: #FFE4F0; margin: 4px 0; }

    /* Logout button */
    .logout-btn { color: #FF3D7F !important; }
"""

# Insert NEW_CSS before the main </style> tag (which is now before </head>)
# Find </style> followed by </head>
insert_marker = '</style>\n  </head>'
if insert_marker in content:
    content = content.replace(insert_marker, NEW_CSS + '\n    ' + insert_marker)

# ============================================================
# STEP 3: Update Navbar - add user button
# ============================================================
OLD_NAVBAR_ACTIONS = """      <!-- Nav Actions -->
      <div class="flex items-center gap-3">
        <!-- Search -->
        <button onclick="toggleSearch()" class="p-2 rounded-full hover:bg-kitty-light transition-colors cursor-pointer" aria-label="搜索">
          <svg class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
          </svg>
        </button>
        <!-- Wishlist -->
        <button onclick="showWishlist()" class="p-2 rounded-full hover:bg-kitty-light transition-colors cursor-pointer relative" aria-label="心愿单">
          <svg class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/>
          </svg>
          <span id="wishlist-badge" class="absolute -top-1 -right-1 w-4 h-4 rounded-full text-white text-xs font-bold flex items-center justify-center hidden" style="background:#FF3D7F;font-size:10px;">0</span>
        </button>
        <!-- Cart -->
        <button onclick="openCart()" class="relative p-2 rounded-full hover:bg-kitty-light transition-colors cursor-pointer" aria-label="购物车">
          <svg class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"/>
          </svg>
          <span id="cart-badge" class="absolute -top-1 -right-1 w-4 h-4 rounded-full text-white text-xs font-bold flex items-center justify-center" style="background:#FF3D7F;font-size:10px;">0</span>
        </button>
        <!-- Mobile menu -->
        <button onclick="toggleMobileMenu()" class="md:hidden p-2 rounded-full hover:bg-kitty-light transition-colors cursor-pointer" aria-label="菜单">
          <svg class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>
      </div>"""

NEW_NAVBAR_ACTIONS = """      <!-- Nav Actions -->
      <div class="flex items-center gap-3">
        <!-- Search -->
        <button onclick="toggleSearch()" class="p-2 rounded-full hover:bg-kitty-light transition-colors cursor-pointer" aria-label="搜索">
          <svg class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
          </svg>
        </button>
        <!-- Wishlist -->
        <button onclick="showWishlist()" class="p-2 rounded-full hover:bg-kitty-light transition-colors cursor-pointer relative" aria-label="心愿单">
          <svg class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/>
          </svg>
          <span id="wishlist-badge" class="absolute -top-1 -right-1 w-4 h-4 rounded-full text-white text-xs font-bold flex items-center justify-center hidden" style="background:#FF3D7F;font-size:10px;">0</span>
        </button>
        <!-- Cart -->
        <button onclick="openCart()" class="relative p-2 rounded-full hover:bg-kitty-light transition-colors cursor-pointer" aria-label="购物车">
          <svg class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"/>
          </svg>
          <span id="cart-badge" class="absolute -top-1 -right-1 w-4 h-4 rounded-full text-white text-xs font-bold flex items-center justify-center" style="background:#FF3D7F;font-size:10px;">0</span>
        </button>
        <!-- User / Login -->
        <div class="relative" id="user-menu-wrapper">
          <button id="user-btn" class="user-btn" onclick="toggleUserMenu()" aria-label="用户">
            <!-- Default: login icon -->
            <svg id="user-icon-default" class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
            </svg>
            <!-- Logged-in: avatar -->
            <span id="user-avatar" class="hidden text-sm font-800" style="color:#FF3D7F;"></span>
          </button>
          <!-- Dropdown -->
          <div id="user-dropdown">
            <div id="dropdown-logged-out">
              <button class="dropdown-item" onclick="openLogin()">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 16l-4-4m0 0l4-4m-4 4h14m-5 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h7a3 3 0 013 3v1"/></svg>
                登录 / 注册
              </button>
            </div>
            <div id="dropdown-logged-in" class="hidden">
              <div class="px-4 py-2 text-xs font-bold" style="color:#CCAAB8;">Member</div>
              <button class="dropdown-item" onclick="openProfile()">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                <span id="dropdown-username"></span>
              </button>
              <button class="dropdown-item" onclick="showOrderHistory()">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/></svg>
                我的订单
              </button>
              <div class="dropdown-divider"></div>
              <button class="dropdown-item logout-btn" onclick="logout()">
                <svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"/></svg>
                退出登录
              </button>
            </div>
          </div>
        </div>
        <!-- Mobile menu -->
        <button onclick="toggleMobileMenu()" class="md:hidden p-2 rounded-full hover:bg-kitty-light transition-colors cursor-pointer" aria-label="菜单">
          <svg class="w-5 h-5" style="color:#FF6B9D;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>
      </div>"""

if OLD_NAVBAR_ACTIONS in content:
    content = content.replace(OLD_NAVBAR_ACTIONS, NEW_NAVBAR_ACTIONS)
else:
    print("WARNING: OLD_NAVBAR_ACTIONS not found - navbar may already be updated or structure changed")

# ============================================================
# STEP 4: Add login/register modal HTML before cart drawer
# ============================================================
CART_DRAWER_MARKER = '<!-- ==================== CART DRAWER ==================== -->'
if CART_DRAWER_MARKER in content:
    LOGIN_MODAL_HTML = """
<!-- ==================== LOGIN / REGISTER MODAL ==================== -->
<div id="login-overlay" onclick="closeLogin(event)">
  <div id="login-box" onclick="event.stopPropagation()">
    <button class="login-close-btn" onclick="closeLogin()">&times;</button>

    <!-- Tabs -->
    <div class="flex mb-6" style="border-bottom:2px solid #FFE4F0;">
      <button class="auth-tab active" id="tab-login" onclick="switchAuthTab('login')">登录</button>
      <button class="auth-tab" id="tab-register" onclick="switchAuthTab('register')">注册</button>
    </div>

    <!-- Login Form -->
    <form id="login-form" onsubmit="submitLogin(event)">
      <div class="mb-4">
        <label class="block text-xs font-bold mb-1" style="color:#C0417A;">邮箱 / 手机号</label>
        <input type="text" id="login-username" class="kitty-input" placeholder="请输入邮箱或手机号" required/>
      </div>
      <div class="mb-5">
        <label class="block text-xs font-bold mb-1" style="color:#C0417A;">密码</label>
        <input type="password" id="login-password" class="kitty-input" placeholder="请输入密码" required/>
      </div>
      <button type="submit" class="login-submit-btn mb-4">登 录</button>
      <p id="login-error" class="text-xs text-center font-bold hidden" style="color:#FF3D7F;"></p>
    </form>

    <!-- Register Form -->
    <form id="register-form" class="hidden" onsubmit="submitRegister(event)">
      <div class="mb-3">
        <label class="block text-xs font-bold mb-1" style="color:#C0417A;">用户名</label>
        <input type="text" id="reg-username" class="kitty-input" placeholder="请输入用户名" required/>
      </div>
      <div class="mb-3">
        <label class="block text-xs font-bold mb-1" style="color:#C0417A;">邮箱</label>
        <input type="email" id="reg-email" class="kitty-input" placeholder="请输入邮箱" required/>
      </div>
      <div class="mb-3">
        <label class="block text-xs font-bold mb-1" style="color:#C0417A;">密码</label>
        <input type="password" id="reg-password" class="kitty-input" placeholder="至少6位密码" required minlength="6"/>
      </div>
      <div class="mb-5">
        <label class="block text-xs font-bold mb-1" style="color:#C0417A;">确认密码</label>
        <input type="password" id="reg-confirm" class="kitty-input" placeholder="再次输入密码" required/>
      </div>
      <button type="submit" class="login-submit-btn mb-4">注 册</button>
      <p id="register-error" class="text-xs text-center font-bold hidden" style="color:#FF3D7F;"></p>
    </form>

    <!-- Divider -->
    <div class="flex items-center gap-3 my-5">
      <div class="flex-1 h-px" style="background:#FFD6E5;"></div>
      <span class="text-xs font-bold" style="color:#CCAAB8;">社交账号登录</span>
      <div class="flex-1 h-px" style="background:#FFD6E5;"></div>
    </div>

    <!-- Social Logins -->
    <div class="flex gap-3">
      <button class="social-btn" onclick="socialLogin('wechat')">
        <span style="font-size:18px;">&#x1F4AC;</span> 微信
      </button>
      <button class="social-btn" onclick="socialLogin('weibo')">
        <span style="font-size:18px;">&#x1F4A8;</span> 微博
      </button>
      <button class="social-btn" onclick="socialLogin('apple')">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#333"><path d="M17.05 20.28c-.98.95-2.05.8-3.08.35-1.09-.46-2.09-.48-3.24 0-1.44.62-2.2.44-3.06-.35C2.79 15.25 3.51 7.5 9.56 7.35c1.85.07 3.02 1.1 4.04 1.1.99 0 2.69-1.17 4.47-1 .81.13 3.07.34 4.51 2.65-3.84 2.37-3.2 6.65.12 8.18zm-5.05-18.28c-.8 1.36-2.19 2.27-3.47 2.09-1.22-.17-2.35-.95-3.07-2.09-.72-1.13-.58-2.55 0-3.67 1.30-2.51 3.74-3.33 5.67-2.08.28.21.52.46.7.74.17.27.3.56.38.85.08.28.12.58.12.88 0 .62-.28 1.17-.33 1.38-.05.22-.16.51-.3.81z"/></svg>
        Apple
      </button>
    </div>

    <!-- Kitty decoration in login box -->
    <div class="text-center mt-5" style="opacity:0.25;">
      <svg width="40" height="40" viewBox="0 0 40 40" fill="none">
        <circle cx="20" cy="22" r="10" fill="#FFB3D1"/>
        <ellipse cx="16" cy="20" rx="3" ry="3.5" fill="#1a1a1a"/>
        <ellipse cx="24" cy="20" rx="3" ry="3.5" fill="#1a1a1a"/>
        <ellipse cx="20" cy="24" rx="2" ry="1.5" fill="#FF6B9D"/>
      </svg>
    </div>
  </div>
</div>

"""
    content = content.replace(CART_DRAWER_MARKER, LOGIN_MODAL_HTML + '\n' + CART_DRAWER_MARKER)

# ============================================================
# STEP 5: Add floating Kitty SVG decorations to hero section
# ============================================================
HERO_END_MARKER = '<!-- Wave bottom -->'
if HERO_END_MARKER in content:
    FLOATING_KITTIES = """
  <!-- Floating Kitty decorations (hero) -->
  <div class="floating-kitty" style="top:10%;left:5%;animation-delay:0s;">
    <svg width="50" height="55" viewBox="0 0 50 55" fill="none"><circle cx="25" cy="30" r="18" fill="#FFB3D1" opacity="0.18"/><ellipse cx="20" cy="27" rx="3" ry="4" fill="#1a1a1a" opacity="0.2"/><ellipse cx="30" cy="27" rx="3" ry="4" fill="#1a1a1a" opacity="0.2"/><ellipse cx="25" cy="32" rx="2" ry="1.5" fill="#FF6B9D" opacity="0.3"/></svg>
  </div>
  <div class="floating-kitty" style="top:15%;right:8%;animation-delay:2s;">
    <svg width="40" height="44" viewBox="0 0 50 55" fill="none"><circle cx="25" cy="30" r="18" fill="#FF6B9D" opacity="0.12"/><ellipse cx="20" cy="27" rx="3" ry="4" fill="#1a1a1a" opacity="0.15"/><ellipse cx="30" cy="27" rx="3" ry="4" fill="#1a1a1a" opacity="0.15"/><ellipse cx="25" cy="32" rx="2" ry="1.5" fill="#FF6B9D" opacity="0.2"/></svg>
  </div>
  <div class="floating-kitty" style="bottom:20%;left:12%;animation-delay:4s;">
    <svg width="35" height="38" viewBox="0 0 50 55" fill="none"><circle cx="25" cy="30" r="18" fill="#B8E8FF" opacity="0.2"/><ellipse cx="20" cy="27" rx="3" ry="4" fill="#1a1a1a" opacity="0.12"/><ellipse cx="30" cy="27" rx="3" ry="4" fill="#1a1a1a" opacity="0.12"/><ellipse cx="25" cy="32" rx="2" ry="1.5" fill="#FF6B9D" opacity="0.18"/></svg>
  </div>
"""
    content = content.replace(HERO_END_MARKER, FLOATING_KITTIES + '\n  ' + HERO_END_MARKER)

# ============================================================
# STEP 6: Add kitty-pattern-bg to About and Features sections
# ============================================================
# About section
content = content.replace('id="about" class="py-20"', 'id="about" class="py-20 kitty-pattern-bg"')
# Features section
content = content.replace('id="features" class="py-20 stripe-bg"', 'id="features" class="py-20 stripe-bg kitty-pattern-bg"')

# ============================================================
# STEP 7: Add Kitty face divider before Testimonials section
# ============================================================
TESTIMONIALS_MARKER = '<!-- ==================== TESTIMONIALS ==================== -->'
if TESTIMONIALS_MARKER in content:
    KITTY_DIVIDER = """
<!-- Kitty Divider -->
<div class="kitty-divider">
  <svg width="36" height="36" viewBox="0 0 40 40" fill="none">
    <circle cx="20" cy="22" r="12" fill="#FFB3D1" opacity="0.5"/>
    <ellipse cx="16" cy="20" rx="2.5" ry="3" fill="#1a1a1a"/>
    <ellipse cx="24" cy="20" rx="2.5" ry="3" fill="#1a1a1a"/>
    <ellipse cx="20" cy="24" rx="1.5" ry="1" fill="#FF6B9D"/>
  </svg>
</div>
"""
    content = content.replace(TESTIMONIALS_MARKER, KITTY_DIVIDER + '\n' + TESTIMONIALS_MARKER)

# ============================================================
# STEP 8: Add patte prints to footer
# ============================================================
FOOTER_MARKER = '<footer class="pt-16 pb-8"'
if FOOTER_MARKER in content:
    content = content.replace(FOOTER_MARKER, '<footer class="pt-16 pb-8 paw-bg"')

# ============================================================
# STEP 9: Add login JS functions and update DOMContentLoaded
# ============================================================
# Find the // INIT section and add login JS before it
INIT_MARKER = '//\u2500' + '\u2500' * 17 + '\n// INIT\n' + '\u2500' * 17
# More robust: find "document.addEventListener('DOMContentLoaded'"
DOM_READY_IDX = content.find("document.addEventListener('DOMContentLoaded'")
if DOM_READY_IDX == -1:
    DOM_READY_IDX = content.find('document.addEventListener("DOMContentLoaded"')

if DOM_READY_IDX != -1:
    LOGIN_JS = """

// ===== LOGIN / REGISTER =====
let currentUser = null;

function checkLoginState() {
  try {
    const saved = localStorage.getItem('hk_user');
    if (saved) { currentUser = JSON.parse(saved); updateUserUI(); }
  } catch(e) {}
}

function updateUserUI() {
  const btn = document.getElementById('user-btn');
  const icon = document.getElementById('user-icon-default');
  const avatar = document.getElementById('user-avatar');
  const ddOut = document.getElementById('dropdown-logged-out');
  const ddIn = document.getElementById('dropdown-logged-in');
  const ddName = document.getElementById('dropdown-username');
  if (!btn) return;
  if (currentUser) {
    if (icon) icon.classList.add('hidden');
    if (avatar) { avatar.classList.remove('hidden'); avatar.textContent = currentUser.username.charAt(0).toUpperCase(); }
    if (ddOut) ddOut.classList.add('hidden');
    if (ddIn) ddIn.classList.remove('hidden');
    if (ddName) ddName.textContent = currentUser.username;
  } else {
    if (icon) icon.classList.remove('hidden');
    if (avatar) { avatar.classList.add('hidden'); avatar.textContent = ''; }
    if (ddOut) ddOut.classList.remove('hidden');
    if (ddIn) ddIn.classList.add('hidden');
  }
}

function toggleUserMenu() {
  const dd = document.getElementById('user-dropdown');
  if (!dd) return;
  dd.classList.toggle('open');
}

function closeUserMenu() {
  const dd = document.getElementById('user-dropdown');
  if (dd) dd.classList.remove('open');
}

// Close dropdown on outside click
document.addEventListener('click', function(e) {
  const wrapper = document.getElementById('user-menu-wrapper');
  if (wrapper && !wrapper.contains(e.target)) closeUserMenu();
});

function openLogin() {
  closeUserMenu();
  const overlay = document.getElementById('login-overlay');
  if (overlay) overlay.classList.add('open');
  document.body.style.overflow = 'hidden';
}

function closeLogin(e) {
  if (e && e.target !== document.getElementById('login-overlay')) return;
  const overlay = document.getElementById('login-overlay');
  if (overlay) overlay.classList.remove('open');
  document.body.style.overflow = '';
  // Clear errors
  const le = document.getElementById('login-error');
  const re = document.getElementById('register-error');
  if (le) { le.classList.add('hidden'); le.textContent = ''; }
  if (re) { re.classList.add('hidden'); re.textContent = ''; }
}

function switchAuthTab(tab) {
  const tLogin = document.getElementById('tab-login');
  const tReg = document.getElementById('tab-register');
  const fLogin = document.getElementById('login-form');
  const fReg = document.getElementById('register-form');
  if (tab === 'login') {
    if (tLogin) tLogin.classList.add('active');
    if (tReg) tReg.classList.remove('active');
    if (fLogin) fLogin.classList.remove('hidden');
    if (fReg) fReg.classList.add('hidden');
  } else {
    if (tLogin) tLogin.classList.remove('active');
    if (tReg) tReg.classList.add('active');
    if (fLogin) fLogin.classList.add('hidden');
    if (fReg) fReg.classList.remove('hidden');
  }
}

function submitLogin(e) {
  e.preventDefault();
  const u = document.getElementById('login-username').value.trim();
  const p = document.getElementById('login-password').value;
  const err = document.getElementById('login-error');
  if (!u || !p) { err.textContent = '请填写所有字段'; err.classList.remove('hidden'); return; }
  // Simulate login
  currentUser = { username: u, email: u.includes('@') ? u : '', loggedInAt: Date.now() };
  localStorage.setItem('hk_user', JSON.stringify(currentUser));
  updateUserUI();
  closeLogin();
  showToast('登录成功！欢迎回来 ' + u + ' 💕');
}

function submitRegister(e) {
  e.preventDefault();
  const u = document.getElementById('reg-username').value.trim();
  const em = document.getElementById('reg-email').value.trim();
  const p = document.getElementById('reg-password').value;
  const c = document.getElementById('reg-confirm').value;
  const err = document.getElementById('register-error');
  if (!u || !em || !p || !c) { err.textContent = '请填写所有字段'; err.classList.remove('hidden'); return; }
  if (p !== c) { err.textContent = '两次密码不一致'; err.classList.remove('hidden'); return; }
  if (p.length < 6) { err.textContent = '密码至少6位'; err.classList.remove('hidden'); return; }
  currentUser = { username: u, email: em, loggedInAt: Date.now() };
  localStorage.setItem('hk_user', JSON.stringify(currentUser));
  updateUserUI();
  closeLogin();
  showToast('注册成功！欢迎加入 Hello Kitty 大家庭 💕');
}

function logout() {
  currentUser = null;
  localStorage.removeItem('hk_user');
  updateUserUI();
  closeUserMenu();
  showToast('已退出登录');
}

function openProfile() {
  closeUserMenu();
  showToast('个人中心功能即将上线 💕');
}

function showOrderHistory() {
  closeUserMenu();
  showToast('订单历史功能即将上线 💕');
}

function socialLogin(platform) {
  showToast(platform + ' 登录功能即将上线 💕');
}

"""
    # Insert before DOMContentLoaded
    content = content[:DOM_READY_IDX] + LOGIN_JS + '\n' + content[DOM_READY_IDX:]

# Now update DOMContentLoaded to call checkLoginState
if 'function checkLoginState()' in content:
    # Add checkLoginState() call inside DOMContentLoaded
    old_init = "document.addEventListener('DOMContentLoaded', () => {\n  renderProducts();\n});"
    new_init = "document.addEventListener('DOMContentLoaded', () => {\n  checkLoginState();\n  renderProducts();\n});"
    if old_init in content:
        content = content.replace(old_init, new_init)
    else:
        # Try double-quote version
        old_init2 = 'document.addEventListener("DOMContentLoaded", () => {\n  renderProducts();\n});'
        new_init2 = 'document.addEventListener("DOMContentLoaded", () => {\n  checkLoginState();\n  renderProducts();\n});'
        if old_init2 in content:
            content = content.replace(old_init2, new_init2)

# ============================================================
# STEP 10: Write the fixed file
# ============================================================
with open(FILE, 'w', encoding='utf-8') as f:
    f.write(content)

print("Fix complete! File written successfully.")
print(f"File length: {len(content)} chars")
# Verify key markers exist
checks = ['</style>', 'id="login-overlay"', 'function checkLoginState', 'function submitLogin', 'kitty-pattern-bg', 'floating-kitty']
for c in checks:
    print(f"  {'OK' if c in content else 'MISSING'}: {c}")
