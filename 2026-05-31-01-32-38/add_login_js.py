import re

FILE = r"C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\index.html"

with open(FILE, 'r', encoding='utf-8') as f:
    content = f.read()

# ===========================================================
# Fix JS: replace DOMContentLoaded block with login JS + updated init
# ===========================================================
OLD_INIT = """document.addEventListener('DOMContentLoaded', () => {
  renderProducts();
});"""

NEW_JS = """// ===== LOGIN / REGISTER =====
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

// ===== INIT =====
document.addEventListener('DOMContentLoaded', () => {
  checkLoginState();
  renderProducts();
});"""

if OLD_INIT in content:
    content = content.replace(OLD_INIT, NEW_JS)
    print("Replaced DOMContentLoaded block with login JS")
else:
    print("WARNING: OLD_INIT not found, trying alternate...")
    # Try with double quotes
    OLD_INIT2 = OLD_INIT.replace("'", '"')
    if OLD_INIT2 in content:
        content = content.replace(OLD_INIT2, NEW_JS)
        print("Replaced with double-quote version")
    else:
        print("ERROR: Could not find DOMContentLoaded block")

# Also fix the user-menu-wrapper reference to user-dropdown (CSS says #user-dropdown)
# Already using correct IDs in the JS above

# Write file
with open(FILE, 'w', encoding='utf-8') as f:
    f.write(content)

print("JS update complete")
print(f"File length: {len(content)} chars")

# Verify
checks = ['let currentUser', 'function checkLoginState', 'function submitLogin', 'checkLoginState()', 'function logout']
for c in checks:
    print(f"  {'OK' if c in content else 'MISSING'}: {c}")
