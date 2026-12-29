import re
import streamlit as st
import streamlit.components.v1 as components

# تنظیمات اولیه صفحه در حالت عریض
st.set_page_config(
    page_title="ماشین حساب مدرن | پروژه میان ترم درس خلاقیت الگوریتمی و برنامه‌نویسی",
    page_icon="🧮",
    layout="wide"
)

# حافظه موقت صفحه
if "expression" not in st.session_state:
    st.session_state.expression = ""
if "sub_display" not in st.session_state:
    st.session_state.sub_display = ""
if "error" not in st.session_state:
    st.session_state.error = ""
if "just_evaluated" not in st.session_state:
    st.session_state.just_evaluated = False
if "history" not in st.session_state:
    st.session_state.history = []
if "theme" not in st.session_state:
    st.session_state.theme = "🔵 آبی نئونی"
if "digit_lang" not in st.session_state:
    st.session_state.digit_lang = "fa"  # پیش‌فرض: اعداد فارسی

# جدول تبدیل اعداد انگلیسی به فارسی با متد رشته‌ای maketrans
fa_digits_table = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

def format_digits(text):
    text = str(text)
    if st.session_state.digit_lang == "fa":
        return text.translate(fa_digits_table)
    return text

# لیست تم‌های رنگی قابل انتخاب
themes_list = ["🔵 آبی نئونی", "🟢 سبز ماتریکسی", "🟡 طلایی-سرمه‌ای"]

# تنظیم رنگ‌های سایت با شرط‌های if / elif / else
current_theme = st.session_state.theme

if current_theme == "🟢 سبز ماتریکسی":
    bg_color = "#030c06"
    glow_1 = "rgba(16, 185, 129, 0.24)"
    glow_2 = "rgba(34, 197, 94, 0.18)"
    glow_top = "rgba(52, 211, 153, 0.14)"
    grid_color = "rgba(34, 197, 94, 0.065)"
    grid_major = "rgba(52, 211, 153, 0.13)"
    primary = "#34d399"
    secondary = "#a3e635"
    primary_glow = "rgba(52, 211, 153, 0.45)"
    card_bg = "rgba(6, 24, 15, 0.76)"
    screen_bg = "rgba(4, 18, 11, 0.94)"
    num_btn_bg = "rgba(10, 34, 22, 0.92)"
    border_primary = "rgba(52, 211, 153, 0.38)"
    border_secondary = "rgba(163, 230, 53, 0.32)"
    btn_grad = "linear-gradient(135deg, #059669 0%, #22c55e 100%)"
    btn_text = "#ffffff"
    btn_shadow = "rgba(16, 185, 129, 0.45)"
    btn_hover_shadow = "rgba(52, 211, 153, 0.75)"
    footer_bg = "linear-gradient(90deg, rgba(5, 150, 105, 0.16), rgba(34, 197, 94, 0.20), rgba(5, 150, 105, 0.16))"

elif current_theme == "🟡 طلایی-سرمه‌ای":
    bg_color = "#080f22"
    glow_1 = "rgba(251, 191, 36, 0.20)"
    glow_2 = "rgba(37, 99, 235, 0.26)"
    glow_top = "rgba(245, 158, 11, 0.15)"
    grid_color = "rgba(251, 191, 36, 0.055)"
    grid_major = "rgba(251, 191, 36, 0.12)"
    primary = "#fbbf24"
    secondary = "#fde68a"
    primary_glow = "rgba(251, 191, 36, 0.42)"
    card_bg = "rgba(15, 27, 56, 0.76)"
    screen_bg = "rgba(11, 20, 44, 0.94)"
    num_btn_bg = "rgba(23, 39, 77, 0.92)"
    border_primary = "rgba(251, 191, 36, 0.40)"
    border_secondary = "rgba(253, 230, 138, 0.30)"
    btn_grad = "linear-gradient(135deg, #d97706 0%, #fbbf24 100%)"
    btn_text = "#0b132b"
    btn_shadow = "rgba(245, 158, 11, 0.42)"
    btn_hover_shadow = "rgba(251, 191, 36, 0.78)"
    footer_bg = "linear-gradient(90deg, rgba(217, 119, 6, 0.16), rgba(251, 191, 36, 0.20), rgba(217, 119, 6, 0.16))"

else:  # تم پیش‌فرض: 🔵 آبی نئونی
    bg_color = "#070b14"
    glow_1 = "rgba(56, 189, 248, 0.22)"
    glow_2 = "rgba(168, 85, 247, 0.22)"
    glow_top = "rgba(14, 165, 233, 0.14)"
    grid_color = "rgba(56, 189, 248, 0.05)"
    grid_major = "rgba(192, 132, 252, 0.11)"
    primary = "#38bdf8"
    secondary = "#c084fc"
    primary_glow = "rgba(56, 189, 248, 0.45)"
    card_bg = "rgba(15, 23, 42, 0.72)"
    screen_bg = "rgba(15, 23, 42, 0.93)"
    num_btn_bg = "rgba(22, 32, 51, 0.92)"
    border_primary = "rgba(56, 189, 248, 0.35)"
    border_secondary = "rgba(192, 132, 252, 0.30)"
    btn_grad = "linear-gradient(135deg, #06b6d4 0%, #8b5cf6 100%)"
    btn_text = "#ffffff"
    btn_shadow = "rgba(139, 92, 246, 0.45)"
    btn_hover_shadow = "rgba(56, 189, 248, 0.75)"
    footer_bg = "linear-gradient(90deg, rgba(6, 182, 212, 0.14), rgba(139, 92, 246, 0.18), rgba(6, 182, 212, 0.14))"

# انتخاب هوشمند فونت اعداد بر اساس زبان انتخابی
if st.session_state.digit_lang == "fa":
    num_font = "'Vazirmatn', sans-serif"
else:
    num_font = "'JetBrains Mono', 'Vazirmatn', monospace"

# تزریق متغیرهای تم و فونت به CSS
st.markdown(f"""
<style>
:root {{
    --bg-color: {bg_color};
    --glow-1: {glow_1};
    --glow-2: {glow_2};
    --glow-top: {glow_top};
    --grid-color: {grid_color};
    --grid-major: {grid_major};
    --primary: {primary};
    --secondary: {secondary};
    --primary-glow: {primary_glow};
    --card-bg: {card_bg};
    --screen-bg: {screen_bg};
    --num-btn-bg: {num_btn_bg};
    --border-primary: {border_primary};
    --border-secondary: {border_secondary};
    --btn-grad: {btn_grad};
    --btn-text: {btn_text};
    --btn-shadow: {btn_shadow};
    --btn-hover-shadow: {btn_hover_shadow};
    --footer-bg: {footer_bg};
    --num-font: {num_font};
}}
</style>
""", unsafe_allow_html=True)

# استایل اصلی صفحه + کاغذ مختصات ریاضی و انیمیشن‌های گرافیکی
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;600;800&family=Lalezar&family=Vazirmatn:wght@400;600;700;800;900&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Vazirmatn', sans-serif !important;
    -webkit-font-smoothing: antialiased;
}

/* پس‌زمینه تیره با کاغذ شطرنجی دوگانه (ریزمقیاس و محورهای اصلی مختصات) */
.stApp {
    background-color: var(--bg-color);
    background-image:
        radial-gradient(circle at 12% 24%, var(--glow-1) 0%, transparent 40%),
        radial-gradient(circle at 88% 76%, var(--glow-2) 0%, transparent 42%),
        radial-gradient(circle at 50% 0%, var(--glow-top) 0%, transparent 48%),
        linear-gradient(var(--grid-major) 1px, transparent 1px),
        linear-gradient(90deg, var(--grid-major) 1px, transparent 1px),
        linear-gradient(var(--grid-color) 1px, transparent 1px),
        linear-gradient(90deg, var(--grid-color) 1px, transparent 1px);
    background-size:
        100% 100%, 100% 100%, 100% 100%,
        160px 160px, 160px 160px,
        32px 32px, 32px 32px;
    color: #f8fafc;
    direction: rtl;
}

#MainMenu, footer, header {
    visibility: hidden;
}

/* لایه گرافیکی برداری ریاضیات در پس‌زمینه */
.math-bg-layer {
    position: fixed;
    inset: 0;
    width: 100vw;
    height: 100vh;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;
}
.math-bg-layer svg {
    width: 100%;
    height: 100%;
}
@keyframes floatSlow {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
}
@keyframes floatReverse {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(10px); }
}
.math-float-1 {
    animation: floatSlow 9s ease-in-out infinite;
}
.math-float-2 {
    animation: floatReverse 11s ease-in-out infinite;
}

/* قرار گرفتن تمام اجزای رابط کاربری روی لایه گرافیکی */
.calc-header, .side-card, .panel-box-header, .calc-screen, .credit-footer, div.stButton {
    position: relative;
    z-index: 2;
}

.block-container, [data-testid="stMainBlockContainer"] {
    max-width: 1140px !important;
    padding-top: 1.4rem !important;
    padding-bottom: 1.5rem !important;
}

/* عنوان اصلی با فونت نمایشی لاله‌زار */
.calc-header {
    text-align: center;
    margin-bottom: 24px;
}
.calc-header h1 {
    margin: 0;
    font-family: 'Lalezar', 'Vazirmatn', sans-serif !important;
    font-size: 2.75rem;
    font-weight: 400;
    letter-spacing: 0.6px;
    background: linear-gradient(90deg, var(--primary), var(--secondary), var(--primary));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 0 16px var(--primary-glow));
}
.calc-header p {
    margin: 4px 0 0 0;
    font-size: 1rem;
    font-weight: 600;
    color: #94a3b8;
}

.side-card {
    direction: rtl;
    text-align: right;
    background: var(--card-bg);
    backdrop-filter: blur(14px);
    border: 1px solid var(--border-primary);
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    margin-bottom: 14px;
}
.side-card-secondary {
    border-color: var(--border-secondary);
}
.side-title {
    font-size: 1.05rem;
    font-weight: 800;
    color: var(--primary);
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid rgba(148, 163, 184, 0.16);
}
.side-title-secondary {
    color: var(--secondary);
}
.panel-box-header {
    direction: rtl;
    text-align: right;
    background: var(--card-bg);
    backdrop-filter: blur(12px);
    border: 1px solid var(--border-primary);
    border-radius: 16px;
    padding: 11px 16px;
    margin-bottom: 10px;
    font-size: 0.98rem;
    font-weight: 800;
    color: var(--primary);
}

.history-item {
    direction: ltr;
    text-align: right;
    font-family: var(--num-font) !important;
    font-variant-numeric: tabular-nums;
    background: rgba(30, 41, 59, 0.72);
    border-right: 3px solid var(--primary);
    border-radius: 10px;
    padding: 9px 12px;
    margin-bottom: 8px;
    font-size: 0.98rem;
    font-weight: 700;
    color: #e2e8f0;
    word-wrap: break-word;
}
.empty-history {
    color: #64748b;
    font-size: 0.88rem;
    text-align: center;
    padding: 18px 6px;
}

.info-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: rgba(30, 41, 59, 0.55);
    border-radius: 10px;
    padding: 7px 12px;
    margin-bottom: 7px;
    font-size: 0.85rem;
    color: #cbd5e1;
}
.key-badge {
    background: var(--btn-grad);
    color: var(--btn-text);
    font-family: 'JetBrains Mono', 'Vazirmatn', monospace !important;
    font-weight: 800;
    padding: 2px 9px;
    border-radius: 8px;
    font-size: 0.8rem;
    direction: ltr;
}
.stat-box {
    display: flex;
    justify-content: space-between;
    gap: 10px;
    margin-top: 12px;
}
.stat-mini {
    flex: 1;
    background: var(--screen-bg);
    border: 1px solid var(--border-secondary);
    border-radius: 12px;
    padding: 10px;
    text-align: center;
}
.stat-num {
    font-family: var(--num-font) !important;
    font-variant-numeric: tabular-nums;
    font-size: 1.3rem;
    font-weight: 800;
    color: var(--primary);
    direction: ltr;
}
.stat-label {
    font-size: 0.78rem;
    color: #94a3b8;
    margin-top: 2px;
}

/* صفحه نمایشگر ماشین حساب */
.calc-screen {
    background: var(--screen-bg);
    backdrop-filter: blur(14px);
    border: 1px solid var(--border-primary);
    border-radius: 18px;
    padding: 18px 22px;
    margin-bottom: 16px;
    box-shadow: 0 0 28px var(--primary-glow), inset 0 2px 10px rgba(0, 0, 0, 0.65);
    min-height: 112px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.calc-sub {
    direction: ltr;
    text-align: right;
    font-family: var(--num-font) !important;
    font-variant-numeric: tabular-nums;
    font-size: 1rem;
    font-weight: 600;
    color: #94a3b8;
    min-height: 24px;
    word-wrap: break-word;
}
.calc-main {
    direction: ltr;
    text-align: right;
    font-family: var(--num-font) !important;
    font-variant-numeric: tabular-nums;
    font-size: 2.35rem;
    font-weight: 800;
    letter-spacing: 0.5px;
    color: #f8fafc;
    text-shadow: 0 0 14px var(--primary-glow);
    word-wrap: break-word;
}
.calc-error {
    direction: rtl;
    text-align: center;
    font-size: 1.05rem;
    font-weight: 700;
    color: #fb7185;
    text-shadow: 0 0 10px rgba(251, 113, 133, 0.4);
}

[data-testid="stHorizontalBlock"] {
    direction: ltr !important;
}
[data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] {
    gap: 0.55rem !important;
}

/* استایل پایه دکمه‌های پنل‌های کناری */
div.stButton > button {
    height: 44px !important;
    border-radius: 12px !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    direction: rtl !important;
    transition: all 0.16s ease !important;
    font-family: 'Vazirmatn', sans-serif !important;
}

/* استایل اختصاصی فقط برای دکمه‌های صفحه کلید در ستون وسط */
[data-testid="stHorizontalBlock"] > div:nth-child(2) [data-testid="stHorizontalBlock"] div.stButton > button {
    height: 60px !important;
    border-radius: 15px !important;
    font-size: 1.35rem !important;
    font-weight: 800 !important;
    direction: ltr !important;
    font-family: var(--num-font) !important;
    font-variant-numeric: tabular-nums;
}

button[kind="secondary"],
[data-testid="baseButton-secondary"],
[data-testid="stBaseButton-secondary"] {
    background: var(--num-btn-bg) !important;
    color: #f1f5f9 !important;
    border: 1px solid rgba(148, 163, 184, 0.24) !important;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3) !important;
}
button[kind="secondary"]:hover,
[data-testid="baseButton-secondary"]:hover,
[data-testid="stBaseButton-secondary"]:hover {
    border-color: var(--primary) !important;
    color: var(--primary) !important;
    box-shadow: 0 0 14px var(--primary-glow) !important;
    transform: translateY(-2px);
}

button[kind="primary"],
[data-testid="baseButton-primary"],
[data-testid="stBaseButton-primary"] {
    background: var(--btn-grad) !important;
    color: var(--btn-text) !important;
    border: none !important;
    box-shadow: 0 0 14px var(--btn-shadow) !important;
}
button[kind="primary"]:hover,
[data-testid="baseButton-primary"]:hover,
[data-testid="stBaseButton-primary"]:hover {
    box-shadow: 0 0 22px var(--btn-hover-shadow) !important;
    transform: translateY(-2px);
}

/* افکت فشرده شدن دکمه هنگام کار با کیبورد */
button.kb-pressed {
    transform: scale(0.93) !important;
    box-shadow: 0 0 24px var(--primary) !important;
    border-color: var(--primary) !important;
}

/* کادر امضا و نام مدرسه */
.credit-footer {
    direction: rtl;
    text-align: center;
    margin-top: 24px;
    padding: 15px 20px;
    border-radius: 16px;
    background: var(--footer-bg);
    backdrop-filter: blur(12px);
    border: 1px solid var(--border-primary);
    box-shadow: 0 0 22px var(--btn-shadow);
}
.credit-school {
    font-family: 'Lalezar', 'Vazirmatn', sans-serif !important;
    font-size: 1.45rem;
    font-weight: 400;
    color: var(--primary);
    margin-bottom: 2px;
    letter-spacing: 0.4px;
}
.credit-author {
    font-size: 0.95rem;
    font-weight: 700;
    color: #e2e8f0;
}

/* مخفی کردن قاب نامرئی اسکریپت کیبورد */
iframe[height="0"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

# گرافیک برداری ریاضیات (موج سینوسی، سهمی، هندسه و فرمول‌های نئونی در پس‌زمینه)
st.markdown("""
<div class="math-bg-layer">
<svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
<defs>
<filter id="mathGlow" x="-20%" y="-20%" width="140%" height="140%">
<feGaussianBlur stdDeviation="2.2" result="blur"/>
<feMerge>
<feMergeNode in="blur"/>
<feMergeNode in="SourceGraphic"/>
</feMerge>
</filter>
</defs>
<g opacity="0.22" stroke="var(--primary)" fill="none" filter="url(#mathGlow)">
<path d="M -20 680 Q 110 520 240 680 T 500 680 T 760 680 T 1020 680 T 1280 680 T 1500 680" stroke-width="1.8"/>
<path d="M -20 710 Q 140 590 300 710 T 620 710 T 940 710 T 1260 710 T 1520 710" stroke="var(--secondary)" stroke-width="1.2" stroke-dasharray="7 7"/>
<path d="M 1060 80 Q 1240 430 1420 80" stroke="var(--secondary)" stroke-width="1.5" stroke-dasharray="5 5"/>
<line x1="1240" y1="60" x2="1240" y2="340" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="1080" y1="260" x2="1400" y2="260" stroke-width="1" stroke-dasharray="4 4"/>
<circle cx="155" cy="185" r="88" stroke-width="1.4" stroke-dasharray="6 4"/>
<circle cx="155" cy="185" r="52" stroke="var(--secondary)" stroke-width="1.1"/>
<polygon points="155,97 231,229 79,229" stroke-width="1.3"/>
<circle cx="1295" cy="735" r="78" stroke="var(--secondary)" stroke-width="1.3"/>
<rect x="1240" y="680" width="110" height="110" stroke-width="1.1" transform="rotate(22 1295 735)"/>
</g>
<g class="math-float-1" fill="var(--primary)" opacity="0.24" font-family="JetBrains Mono, monospace" filter="url(#mathGlow)">
<text x="58" y="95" font-size="38" font-weight="800">∑</text>
<text x="265" y="135" font-size="22" font-weight="700">e^(iπ) + 1 = 0</text>
<text x="48" y="425" font-size="54" font-weight="600">∫</text>
<text x="86" y="418" font-size="18">f(x) dx</text>
<text x="72" y="790" font-size="26" font-weight="700">a² + b² = c²</text>
<text x="285" y="835" font-size="40" font-weight="700">π</text>
<text x="115" y="560" font-size="28">√(x² + y²)</text>
</g>
<g class="math-float-2" fill="var(--secondary)" opacity="0.24" font-family="JetBrains Mono, monospace" filter="url(#mathGlow)">
<text x="1125" y="110" font-size="21" font-weight="700">f(x) = sin(x) + cos(x)</text>
<text x="1315" y="210" font-size="42" font-weight="700">∞</text>
<text x="1265" y="445" font-size="24" font-weight="700">Δ = b² - 4ac</text>
<text x="1340" y="560" font-size="36" font-weight="700">θ</text>
<text x="1085" y="830" font-size="20" font-weight="700">lim x→∞ (1 + 1/x)^x = e</text>
<text x="1365" y="345" font-size="30" font-weight="700">λ</text>
<text x="1145" y="610" font-size="32" font-weight="700">±</text>
</g>
</svg>
</div>
""", unsafe_allow_html=True)

operators = ["÷", "×", "-", "+"]
allowed_chars = list("0123456789.+-*/eE")

# توابع تغییر تم و زبان اعداد
def set_theme(theme_name):
    st.session_state.theme = theme_name

def set_digit_lang(lang):
    st.session_state.digit_lang = lang

# تابع محاسبه ایمن عبارت ریاضی
def evaluate_expression(expr):
    clean_expr = expr.replace("×", "*").replace("÷", "/").replace("%", "/100")
    clean_expr = re.sub(r"(?<![0-9.])0+(\d)", r"\1", clean_expr)

    for ch in clean_expr:
        if ch not in allowed_chars:
            return None, "خطا: ورودی نامعتبر است!"
    try:
        result = eval(clean_expr)
        if isinstance(result, float):
            if result.is_integer() and abs(result) < 1e15:
                return str(int(result)), ""
            if abs(result) >= 1e12 or (result != 0 and abs(result) < 1e-6):
                return f"{result:.6g}", ""
            formatted = f"{round(result, 8):.8f}".rstrip("0").rstrip(".")
            return ("0" if formatted in ("", "-0") else formatted), ""
        return str(result), ""
    except ZeroDivisionError:
        return None, "خطا: تقسیم بر صفر ممکن نیست!"
    except Exception:
        return None, "خطا: فرمول ناقص است!"

# تابع پاک کردن لیست تاریخچه
def clear_history():
    st.session_state.history = []

# تابع مدیریت کلیک روی دکمه‌های ماشین حساب
def handle_click(label):
    st.session_state.error = ""
    expr = st.session_state.expression

    if label == "C":
        st.session_state.expression = ""
        st.session_state.sub_display = ""
        st.session_state.just_evaluated = False

    elif label == "⌫":
        if st.session_state.just_evaluated:
            st.session_state.expression = ""
            st.session_state.sub_display = ""
            st.session_state.just_evaluated = False
        else:
            st.session_state.expression = expr[:-1]

    elif label == "=":
        if expr == "":
            return
        res, err = evaluate_expression(expr)
        if err:
            st.session_state.error = err
            st.session_state.expression = ""
            st.session_state.sub_display = ""
        else:
            st.session_state.sub_display = f"{expr} ="
            st.session_state.expression = res
            st.session_state.just_evaluated = True
            st.session_state.history.insert(0, f"{expr} = {res}")
            st.session_state.history = st.session_state.history[:6]

    elif label in operators:
        if expr == "" and label != "-":
            return
        if expr == "-" and label != "-":
            return
        st.session_state.just_evaluated = False
        if expr and expr[-1] in operators:
            st.session_state.expression = expr[:-1] + label
        else:
            st.session_state.expression = expr + label

    elif label == "%":
        if expr != "" and expr[-1].isdigit():
            st.session_state.just_evaluated = False
            st.session_state.expression = expr + "%"

    elif label == ".":
        if st.session_state.just_evaluated or expr == "":
            st.session_state.expression = "0."
            st.session_state.just_evaluated = False
        elif expr[-1] in operators:
            st.session_state.expression = expr + "0."
        elif expr[-1] == "%":
            st.session_state.expression = expr + "×0."
        else:
            last_number = expr
            for op in operators:
                last_number = last_number.split(op)[-1]
            if "." not in last_number:
                st.session_state.expression = expr + "."

    else:
        if st.session_state.just_evaluated:
            st.session_state.expression = label
            st.session_state.sub_display = ""
            st.session_state.just_evaluated = False
        elif expr.endswith("%"):
            st.session_state.expression = expr + "×" + label
        else:
            st.session_state.expression = expr + label

# عنوان اصلی بالای صفحه
st.markdown("""
<div class="calc-header">
    <h1>ماشین حساب مدرن</h1>
    <p>پروژه میان ترم درس خلاقیت الگوریتمی و برنامه‌نویسی</p>
</div>
""", unsafe_allow_html=True)

# چیدمان سه ستونه
col_left, col_center, col_right = st.columns([1, 1.35, 1], gap="large")

# --- پنل سمت چپ: تاریخچه محاسبات ---
with col_left:
    if st.session_state.history:
        items_html = "".join(
            f'<div class="history-item">{format_digits(item)}</div>'
            for item in st.session_state.history
        )
    else:
        items_html = '<div class="empty-history">هنوز محاسبه‌ای انجام نشده است.<br>نتیجه محاسباتت اینجا ثبت می‌شود.</div>'

    st.markdown(f"""
    <div class="side-card">
        <div class="side-title">🕒 تاریخچه محاسبات</div>
        {items_html}
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.history:
        st.button("پاک کردن تاریخچه", key="btn_clear_history", use_container_width=True, on_click=clear_history)

# --- پنل وسط: ماشین حساب اصلی + امضا ---
with col_center:
    if st.session_state.error:
        main_html = f'<div class="calc-error">{st.session_state.error}</div>'
    else:
        raw_display = st.session_state.expression if st.session_state.expression else "0"
        main_html = f'<div class="calc-main">{format_digits(raw_display)}</div>'

    sub_formatted = format_digits(st.session_state.sub_display)

    st.markdown(f"""
    <div class="calc-screen">
        <div class="calc-sub">{sub_formatted}</div>
        {main_html}
    </div>
    """, unsafe_allow_html=True)

    button_rows = [
        ["C", "⌫", "%", "÷"],
        ["7", "8", "9", "×"],
        ["4", "5", "6", "-"],
        ["1", "2", "3", "+"],
        ["0", ".", "="]
    ]
    neon_buttons = ["÷", "×", "-", "+", "="]

    for row in button_rows:
        col_sizes = [1, 1, 2] if len(row) == 3 else [1, 1, 1, 1]
        cols = st.columns(col_sizes)
        for col, label in zip(cols, row):
            btn_type = "primary" if label in neon_buttons else "secondary"
            col.button(
                format_digits(label),
                key=f"btn_{label}",
                type=btn_type,
                use_container_width=True,
                on_click=handle_click,
                args=(label,)
            )

    st.markdown("""
    <div class="credit-footer">
        <div class="credit-school">🏫 مدرسه مکتب الامیر</div>
        <div class="credit-author">ساخته شده توسط محمد طه جمشیدی</div>
    </div>
    """, unsafe_allow_html=True)

# --- پنل سمت راست: زبان اعداد + انتخاب تم + راهنمای کیبورد و آمار ---
with col_right:
    st.markdown('<div class="panel-box-header">🔢 نوع نمایش اعداد</div>', unsafe_allow_html=True)
    lang_col_en, lang_col_fa = st.columns(2)
    lang_col_en.button(
        "123 انگلیسی",
        key="lang_en",
        type="primary" if st.session_state.digit_lang == "en" else "secondary",
        use_container_width=True,
        on_click=set_digit_lang,
        args=("en",)
    )
    lang_col_fa.button(
        "۱۲۳ فارسی",
        key="lang_fa",
        type="primary" if st.session_state.digit_lang == "fa" else "secondary",
        use_container_width=True,
        on_click=set_digit_lang,
        args=("fa",)
    )

    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

    st.markdown('<div class="panel-box-header">🎨 انتخاب تم رنگی</div>', unsafe_allow_html=True)
    for theme_name in themes_list:
        btn_type = "primary" if st.session_state.theme == theme_name else "secondary"
        st.button(
            theme_name,
            key=f"theme_{theme_name}",
            type=btn_type,
            use_container_width=True,
            on_click=set_theme,
            args=(theme_name,)
        )

    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

    total_calcs = format_digits(len(st.session_state.history))
    last_ans = format_digits(st.session_state.history[0].split("=")[-1].strip()) if st.session_state.history else "—"

    st.markdown(f"""
    <div class="side-card side-card-secondary">
        <div class="side-title side-title-secondary">⌨️ راهنمای کیبورد و آمار</div>
        <div class="info-row">
            <span>محاسبه نتیجه (=)</span>
            <span class="key-badge">Enter</span>
        </div>
        <div class="info-row">
            <span>حذف آخرین رقم (⌫)</span>
            <span class="key-badge">Backspace</span>
        </div>
        <div class="info-row">
            <span>پاک کردن کامل (C)</span>
            <span class="key-badge">Esc / C</span>
        </div>
        <div class="info-row">
            <span>عملگرها و اعداد</span>
            <span class="key-badge">0-9 + - * /</span>
        </div>
        <div class="stat-box">
            <div class="stat-mini">
                <div class="stat-num">{total_calcs}</div>
                <div class="stat-label">محاسبات اخیر</div>
            </div>
            <div class="stat-mini">
                <div class="stat-num">{last_ans}</div>
                <div class="stat-label">آخرین نتیجه</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# اسکریپت اتصال کیبورد فیزیکی (انگلیسی، فارسی و Numpad) به دکمه‌های ماشین حساب
components.html("""
<script>
(function() {
    try {
        const doc = window.parent.document;
        const win = window.parent;

        if (win._calcKeyHandler) {
            doc.removeEventListener('keydown', win._calcKeyHandler, true);
        }

        const faDigits = ['۰','۱','۲','۳','۴','۵','۶','۷','۸','۹'];

        function getCandidates(e) {
            const k = e.key;
            const c = e.code;

            if (k >= '0' && k <= '9') return [k, faDigits[parseInt(k, 10)]];
            const faIdx = faDigits.indexOf(k);
            if (faIdx !== -1) return [String(faIdx), k];

            if (k === '+') return ['+'];
            if (k === '-') return ['-'];
            if (k === '*' || k === '×') return ['×'];
            if (k === '/' || k === '÷') return ['÷'];
            if (k === '%') return ['%'];
            if (k === '.' || k === '٫') return ['.'];
            if (k === 'Enter' || k === '=') return ['='];
            if (k === 'Backspace') return ['⌫'];
            if (k === 'Escape' || k === 'Delete' || k === 'c' || k === 'C') return ['C'];

            // پشتیبانی از چیدمان کیبورد فارسی و Numpad
            if (c === 'NumpadAdd') return ['+'];
            if (c === 'NumpadSubtract') return ['-'];
            if (c === 'NumpadMultiply') return ['×'];
            if (c === 'NumpadDivide') return ['÷'];
            if (c === 'NumpadDecimal') return ['.'];
            if (c === 'NumpadEnter') return ['='];
            if (c === 'KeyC') return ['C'];
            if (c && c.startsWith('Numpad') && c.length === 7) {
                const d = c.charAt(6);
                if (d >= '0' && d <= '9') return [d, faDigits[parseInt(d, 10)]];
            }
            if (c && c.startsWith('Digit') && !e.shiftKey) {
                const d = c.charAt(5);
                if (d >= '0' && d <= '9') return [d, faDigits[parseInt(d, 10)]];
            }
            return null;
        }

        win._calcKeyHandler = function(e) {
            if (e.ctrlKey || e.metaKey || e.altKey) return;
            const tag = doc.activeElement ? doc.activeElement.tagName : '';
            if (tag === 'INPUT' || tag === 'TEXTAREA') return;

            const targets = getCandidates(e);
            if (!targets) return;

            const buttons = doc.querySelectorAll('div.stButton > button');
            for (const btn of buttons) {
                const txt = (btn.innerText || btn.textContent || '').trim();
                if (targets.includes(txt)) {
                    e.preventDefault();
                    e.stopPropagation();
                    if (doc.activeElement && doc.activeElement.blur) {
                        doc.activeElement.blur();
                    }
                    btn.classList.add('kb-pressed');
                    setTimeout(() => btn.classList.remove('kb-pressed'), 140);
                    btn.click();
                    break;
                }
            }
        };

        doc.addEventListener('keydown', win._calcKeyHandler, true);
    } catch (err) {
        console.log('Keyboard listener error:', err);
    }
})();
</script>
""", height=0, width=0)
