from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

# ── Palette (matches the HTML) ─────────────────────────────────────────────
INDIGO   = RGBColor(0x43, 0x18, 0xFF)   # #4318FF  – primary
EMERALD  = RGBColor(0x10, 0xB9, 0x81)   # #10b981  – green
AMBER    = RGBColor(0xF5, 0x9E, 0x0B)   # #f59e0b
PINK     = RGBColor(0xEC, 0x48, 0x99)   # #ec4899
DARK_NAV = RGBColor(0x1E, 0x1B, 0x4B)   # hero bg dark
MID_NAV  = RGBColor(0x31, 0x2E, 0x81)   # hero bg mid
LIGHT_BG = RGBColor(0xF8, 0xF9, 0xFA)   # dashboard bg
WHITE    = RGBColor(0xFF, 0xFF, 0xFF)
DARK     = RGBColor(0x1A, 0x1A, 0x1A)
GRAY     = RGBColor(0x8F, 0x9B, 0xBA)
CARD_BG  = RGBColor(0xFF, 0xFF, 0xFF)
PURPLE_L = RGBColor(0x66, 0x7E, 0xEA)   # auth gradient start
PURPLE_D = RGBColor(0x76, 0x4B, 0xA2)   # auth gradient end
GREEN_L  = RGBColor(0x22, 0xC5, 0x5E)

# ── Helpers ────────────────────────────────────────────────────────────────
def rect(slide, l, t, w, h, rgb, alpha_pct=None):
    s = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    s.line.fill.background()
    s.fill.solid()
    s.fill.fore_color.rgb = rgb
    return s

def txt(slide, text, l, t, w, h, size=13, bold=False, color=WHITE,
        align=PP_ALIGN.LEFT, italic=False, wrap=True):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tb.word_wrap = wrap
    tf = tb.text_frame
    tf.word_wrap = wrap
    p  = tf.paragraphs[0]
    p.alignment = align
    r  = p.add_run()
    r.text = text
    r.font.size   = Pt(size)
    r.font.bold   = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return tb

def card(slide, l, t, w, h, rgb=CARD_BG, shadow=True):
    # white card with subtle border
    c = rect(slide, l, t, w, h, rgb)
    c.line.color.rgb = RGBColor(0xE9, 0xEC, 0xEF)
    c.line.width = Pt(0.5)
    return c

def progress_bar(slide, l, t, w, pct, color=INDIGO, bg=RGBColor(0xF0,0xF0,0xF0), h=0.09):
    rect(slide, l, t, w, h, bg)
    if pct > 0:
        rect(slide, l, t, w * pct / 100, h, color)

def badge(slide, label, l, t, bg_rgb, fg_rgb):
    rect(slide, l, t, 1.1, 0.28, bg_rgb)
    txt(slide, label, l+0.05, t+0.03, 1.0, 0.22, size=9, bold=True, color=fg_rgb, align=PP_ALIGN.CENTER)

def slide_label(slide, label, color=INDIGO):
    """small top-right slide label"""
    txt(slide, label, 11.5, 0.12, 1.7, 0.3, size=10, color=color, align=PP_ALIGN.RIGHT, italic=True)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 – Title / Cover
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, DARK_NAV)
rect(s, 0, 0, 6.5, 7.5, MID_NAV)          # left panel
rect(s, 0, 0, 0.12, 7.5, EMERALD)          # left accent bar

# Logo box
rect(s, 0.55, 1.1, 0.55, 0.55, EMERALD)
txt(s, "FL", 0.55, 1.1, 0.55, 0.55, size=18, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 1.2, 1.12, 4.5, 0.5, size=22, bold=True, color=WHITE)

txt(s, "Demo Presentation", 0.55, 1.85, 5.5, 0.4, size=13, color=RGBColor(0xA5,0xB4,0xFC), italic=True)
rect(s, 0.55, 2.35, 3.5, 0.06, EMERALD)

txt(s, "Track Your Learning Journey", 0.55, 2.55, 5.8, 0.65, size=20, bold=True, color=WHITE)
txt(s, "A self-contained frontend demo showcasing\nHome Page · Login · Sign Up · Dashboard\nCourses · Certificates · Add Course Modal",
    0.55, 3.3, 5.8, 1.2, size=13, color=RGBColor(0xC7,0xD2,0xFE))

# Feature pills (right side)
pills = [("🏠","Home Page"),("🔐","Login"),("📝","Sign Up"),
         ("📊","Dashboard"),("📚","My Courses"),("🏆","Certificates")]
for i,(icon,label) in enumerate(pills):
    col = i % 2
    row = i // 2
    bx = 7.2 + col * 2.9
    by = 1.3 + row * 1.7
    card(s, bx, by, 2.6, 1.4, RGBColor(0x2D,0x27,0x6B))
    txt(s, icon, bx+0.2, by+0.15, 0.5, 0.5, size=22, color=WHITE)
    txt(s, label, bx+0.75, by+0.22, 1.7, 0.4, size=13, bold=True, color=WHITE)

txt(s, "presentation_demo.html  ·  Pure HTML / CSS / JS  ·  No backend required",
    0.55, 6.9, 12.5, 0.35, size=10, color=RGBColor(0x6B,0x72,0x80), italic=True)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 – Home / Landing Page
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, DARK_NAV)
slide_label(s, "Screen 1 of 6", RGBColor(0xA5,0xB4,0xFC))

# Simulated nav bar
rect(s, 0, 0, 13.33, 0.55, RGBColor(0x1A,0x17,0x40))
rect(s, 0.3, 0.12, 0.32, 0.32, EMERALD)
txt(s, "FL", 0.3, 0.12, 0.32, 0.32, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 0.68, 0.14, 2.5, 0.28, size=12, bold=True, color=WHITE)
for i, lbl in enumerate(["Home","Login","Sign Up","Demo Dashboard →"]):
    txt(s, lbl, 7.5 + i*1.35, 0.16, 1.3, 0.25, size=10,
        color=EMERALD if i==3 else RGBColor(0xC7,0xD2,0xFE))

# Hero text (left)
txt(s, "🎓 Free Learning, Organized", 0.5, 0.85, 5.5, 0.35, size=11,
    color=RGBColor(0xC7,0xD2,0xFE))
txt(s, "Track Your", 0.5, 1.25, 5.5, 0.55, size=30, bold=True, color=WHITE)
txt(s, "Learning Journey", 0.5, 1.78, 5.5, 0.55, size=30, bold=True, color=EMERALD)
txt(s, "FreeLearn LMS helps self-learners organize, track,\nand manage courses from YouTube, Google, Microsoft\nLearn and more — all in one place.",
    0.5, 2.45, 5.5, 0.9, size=12, color=RGBColor(0xC7,0xD2,0xFE))

# Buttons
rect(s, 0.5, 3.5, 1.9, 0.42, EMERALD)
txt(s, "Get Started Free", 0.5, 3.52, 1.9, 0.38, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
rect(s, 2.55, 3.5, 2.1, 0.42, RGBColor(0x2D,0x27,0x6B))
txt(s, "View Demo Dashboard", 2.55, 3.52, 2.1, 0.38, size=11, color=WHITE, align=PP_ALIGN.CENTER)

# Feature pills bottom
pills2 = ["📚 Course Management","📊 Progress Analytics","🏆 Certificate Vault",
          "🔥 Streak Tracking","👑 Admin Dashboard","🌙 Dark Mode"]
for i, p in enumerate(pills2):
    rect(s, 0.4 + i*2.15, 4.2, 2.0, 0.35, RGBColor(0x2D,0x27,0x6B))
    txt(s, p, 0.4 + i*2.15, 4.22, 2.0, 0.3, size=10, color=RGBColor(0xC7,0xD2,0xFE), align=PP_ALIGN.CENTER)

# Mini stat cards (right side)
stat_cards = [("Courses Tracked","12","↑ 3 this week"),("Completed","4","🏆 Certified")]
for i,(lbl,val,sub) in enumerate(stat_cards):
    bx = 6.8 + i*3.1
    card(s, bx, 0.75, 2.8, 1.3, RGBColor(0x2D,0x27,0x6B))
    txt(s, lbl.upper(), bx+0.15, 0.85, 2.5, 0.25, size=8, color=GRAY)
    txt(s, val, bx+0.15, 1.1, 2.5, 0.45, size=26, bold=True, color=WHITE)
    txt(s, sub, bx+0.15, 1.55, 2.5, 0.25, size=9, color=GRAY)

card(s, 6.8, 2.2, 6.0, 0.9, RGBColor(0x2D,0x27,0x6B))
txt(s, "CURRENT STREAK", 7.0, 2.28, 3.0, 0.25, size=8, color=GRAY)
txt(s, "🔥 7 Days", 7.0, 2.52, 3.0, 0.38, size=18, bold=True, color=WHITE)
txt(s, "Keep it going!", 10.2, 2.6, 2.4, 0.3, size=10, color=GRAY)

card(s, 6.8, 3.25, 6.0, 1.0, RGBColor(0x2D,0x27,0x6B))
txt(s, "DSA Basics", 7.0, 3.33, 3.0, 0.3, size=11, bold=True, color=WHITE)
txt(s, "75%", 11.8, 3.33, 0.8, 0.3, size=11, color=EMERALD, align=PP_ALIGN.RIGHT)
progress_bar(s, 7.0, 3.72, 5.6, 75, EMERALD, RGBColor(0x3D,0x37,0x8B), h=0.12)

# Slide title label
txt(s, "HOME PAGE  ·  Landing Screen", 0.4, 6.95, 8.0, 0.35, size=11, bold=True,
    color=RGBColor(0xA5,0xB4,0xFC))

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 – Login Page
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, PURPLE_L)
slide_label(s, "Screen 2 of 6", RGBColor(0xC7,0xD2,0xFE))

# Auth card
card(s, 1.5, 0.6, 10.3, 6.3, WHITE)

# Left panel (purple gradient)
rect(s, 1.5, 0.6, 4.5, 6.3, PURPLE_L)
txt(s, "📚", 3.3, 1.1, 1.0, 0.9, size=44, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 1.7, 2.2, 4.0, 0.55, size=20, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "Welcome back! Login to access your\npersonalized learning dashboard and\ncontinue your educational journey.",
    1.7, 2.9, 4.0, 1.0, size=12, color=RGBColor(0xE0,0xE7,0xFF), align=PP_ALIGN.CENTER)

# Right panel (form)
txt(s, "Login", 6.3, 0.95, 5.0, 0.55, size=24, bold=True, color=DARK)
txt(s, "Enter your credentials to access your account",
    6.3, 1.55, 5.0, 0.35, size=11, color=GRAY)

# Email field
txt(s, "Email Address", 6.3, 2.1, 4.8, 0.28, size=11, bold=True, color=DARK)
rect(s, 6.3, 2.42, 4.8, 0.42, WHITE)
card(s, 6.3, 2.42, 4.8, 0.42)
txt(s, "demo@freelearmlms.com", 6.45, 2.48, 4.5, 0.3, size=11, color=GRAY)

# Password field
txt(s, "Password", 6.3, 3.0, 4.8, 0.28, size=11, bold=True, color=DARK)
rect(s, 6.3, 3.32, 4.8, 0.42, WHITE)
card(s, 6.3, 3.32, 4.8, 0.42)
txt(s, "••••••••", 6.45, 3.38, 4.5, 0.3, size=13, color=GRAY)

# Login button
rect(s, 6.3, 3.9, 4.8, 0.48, PURPLE_L)
txt(s, "Login", 6.3, 3.93, 4.8, 0.42, size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# Switch link
txt(s, "Don't have an account?  Create Account",
    6.3, 4.55, 4.8, 0.3, size=11, color=GRAY, align=PP_ALIGN.CENTER)
txt(s, "← Back to Home", 6.3, 4.88, 4.8, 0.28, size=10, color=PURPLE_L, align=PP_ALIGN.CENTER)

# Callout annotations
rect(s, 0.2, 2.3, 1.1, 0.32, EMERALD)
txt(s, "Pre-filled", 0.2, 2.32, 1.1, 0.28, size=9, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
rect(s, 0.2, 3.2, 1.1, 0.32, EMERALD)
txt(s, "Mock auth", 0.2, 3.22, 1.1, 0.28, size=9, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

txt(s, "LOGIN PAGE  ·  Authentication Screen", 0.4, 6.95, 8.0, 0.35, size=11, bold=True, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 – Sign Up Page
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, PURPLE_L)
slide_label(s, "Screen 3 of 6", RGBColor(0xC7,0xD2,0xFE))

card(s, 1.5, 0.5, 10.3, 6.5, WHITE)
rect(s, 1.5, 0.5, 4.5, 6.5, PURPLE_D)

txt(s, "🚀", 3.3, 1.0, 1.0, 0.9, size=44, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "Join FreeLearn", 1.7, 2.1, 4.0, 0.55, size=20, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "Create your free account and start\norganizing all your online courses\nin one powerful dashboard.",
    1.7, 2.8, 4.0, 1.0, size=12, color=RGBColor(0xE0,0xE7,0xFF), align=PP_ALIGN.CENTER)

txt(s, "Create Account", 6.3, 0.85, 5.0, 0.55, size=22, bold=True, color=DARK)
txt(s, "Start your learning journey today", 6.3, 1.45, 5.0, 0.3, size=11, color=GRAY)

fields = [("Full Name","Your full name",2.0),("Email Address","you@example.com",2.75),("Password","Create a strong password",3.5)]
for label, ph, ty in fields:
    txt(s, label, 6.3, ty, 4.8, 0.28, size=11, bold=True, color=DARK)
    card(s, 6.3, ty+0.32, 4.8, 0.38)
    txt(s, ph, 6.45, ty+0.37, 4.5, 0.28, size=11, color=GRAY)

rect(s, 6.3, 4.15, 4.8, 0.48, PURPLE_D)
txt(s, "Create Account", 6.3, 4.18, 4.8, 0.42, size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

txt(s, "Already have an account?  Login",
    6.3, 4.78, 4.8, 0.3, size=11, color=GRAY, align=PP_ALIGN.CENTER)

# Validation note
rect(s, 11.0, 3.4, 2.1, 0.55, RGBColor(0xFF,0xF3,0xE0))
txt(s, "⚠ Min 6 chars\nvalidation", 11.05, 3.42, 2.0, 0.5, size=9, color=AMBER)

txt(s, "SIGN UP PAGE  ·  Registration Screen", 0.4, 6.95, 8.0, 0.35, size=11, bold=True, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 5 – Dashboard Home Tab
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, LIGHT_BG)
slide_label(s, "Screen 4 of 6", GRAY)

# Top bar
rect(s, 0, 0, 13.33, 0.55, WHITE)
rect(s, 0, 0.53, 13.33, 0.02, RGBColor(0xE9,0xEC,0xEF))
rect(s, 0.3, 0.12, 0.32, 0.32, INDIGO)
txt(s, "FL", 0.3, 0.12, 0.32, 0.32, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 0.68, 0.14, 2.5, 0.28, size=12, bold=True, color=INDIGO)
nav_items = [("🏠 Home", True),("📚 My Courses", False),("🏆 Certificates", False)]
for i,(lbl,active) in enumerate(nav_items):
    col = INDIGO if active else GRAY
    txt(s, lbl, 5.5 + i*2.0, 0.16, 1.8, 0.25, size=11, bold=active, color=col)
    if active:
        rect(s, 5.5 + i*2.0, 0.52, 1.8, 0.03, INDIGO)
txt(s, "Hi, Demo User", 10.2, 0.16, 1.5, 0.25, size=10, color=GRAY)
rect(s, 11.8, 0.1, 0.36, 0.36, PURPLE_L)
txt(s, "D", 11.8, 0.1, 0.36, 0.36, size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# Greeting
txt(s, "Good morning, Demo User! 👋", 0.5, 0.75, 8.0, 0.45, size=18, bold=True, color=DARK)
txt(s, "Here's your learning overview for today.", 0.5, 1.22, 6.0, 0.3, size=11, color=GRAY)

# Stat cards
stats = [("TOTAL COURSES","5","📚",INDIGO),("COMPLETED","2","✅",EMERALD),
         ("CERTIFICATES","2","🏆",AMBER),("DAY STREAK","7","🔥",PINK)]
for i,(lbl,val,icon,col) in enumerate(stats):
    bx = 0.4 + i*3.2
    card(s, bx, 1.65, 3.0, 1.1)
    txt(s, lbl + "  " + icon, bx+0.2, 1.75, 2.6, 0.28, size=9, bold=True, color=GRAY)
    txt(s, val, bx+0.2, 2.05, 2.6, 0.55, size=28, bold=True, color=DARK)

# Continue learning card
card(s, 0.4, 2.95, 12.5, 1.55)
rect(s, 0.55, 3.1, 1.8, 1.1, RGBColor(0x1E,0x1B,0x4B))
txt(s, "💻", 0.55, 3.1, 1.8, 1.1, size=30, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "CONTINUE LEARNING", 2.55, 3.08, 5.0, 0.25, size=8, bold=True, color=GRAY)
txt(s, "Basics of Data Structures & Algorithms", 2.55, 3.35, 7.5, 0.38, size=14, bold=True, color=DARK)
txt(s, "Master the fundamentals of DSA — arrays, linked lists, trees, graphs and sorting algorithms.",
    2.55, 3.76, 7.5, 0.3, size=10, color=GRAY)
txt(s, "Progress", 2.55, 4.12, 2.0, 0.25, size=10, color=GRAY)
txt(s, "75% · 15/20 lessons", 8.0, 4.12, 2.5, 0.25, size=10, bold=True, color=INDIGO, align=PP_ALIGN.RIGHT)
progress_bar(s, 2.55, 4.4, 7.5, 75, INDIGO, RGBColor(0xF0,0xF0,0xF0), h=0.1)
rect(s, 10.3, 3.2, 2.3, 0.42, INDIGO)
txt(s, "Continue Learning →", 10.3, 3.23, 2.3, 0.36, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# Mini course cards (3 across)
mini_courses = [
    ("💻","Basics of DSA","YouTube",75,INDIGO,"In Progress"),
    ("🐍","Python for Beginners","freeCodeCamp",100,EMERALD,"Completed"),
    ("☁️","AWS Cloud Practitioner","AWS Learn",40,AMBER,"In Progress"),
]
for i,(icon,title,plat,pct_v,col,status) in enumerate(mini_courses):
    bx = 0.4 + i*4.3
    card(s, bx, 4.7, 4.0, 2.55)
    icon_bg = [INDIGO, EMERALD, AMBER][i]
    rect(s, bx+0.2, 4.82, 0.45, 0.42, icon_bg)
    txt(s, icon, bx+0.2, 4.82, 0.45, 0.42, size=18, color=WHITE, align=PP_ALIGN.CENTER)
    txt(s, title, bx+0.2, 5.35, 3.5, 0.35, size=12, bold=True, color=DARK)
    txt(s, "📍 " + plat, bx+0.2, 5.72, 3.5, 0.25, size=10, color=GRAY)
    progress_bar(s, bx+0.2, 6.05, 3.5, pct_v, col, RGBColor(0xF0,0xF0,0xF0), h=0.08)
    txt(s, f"{pct_v}%", bx+3.3, 5.95, 0.5, 0.25, size=10, bold=True, color=INDIGO, align=PP_ALIGN.RIGHT)
    rect(s, bx+0.2, 6.22, 1.7, 0.32, INDIGO)
    txt(s, "Continue", bx+0.2, 6.24, 1.7, 0.28, size=10, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    rect(s, bx+2.05, 6.22, 1.65, 0.32, LIGHT_BG)
    txt(s, "Update", bx+2.05, 6.24, 1.65, 0.28, size=10, color=DARK, align=PP_ALIGN.CENTER)

txt(s, "DASHBOARD  ·  Home Tab", 0.4, 7.15, 8.0, 0.3, size=11, bold=True, color=INDIGO)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 6 – My Courses Tab
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, LIGHT_BG)
slide_label(s, "Screen 5 of 6", GRAY)

# Top bar
rect(s, 0, 0, 13.33, 0.55, WHITE)
rect(s, 0, 0.53, 13.33, 0.02, RGBColor(0xE9,0xEC,0xEF))
rect(s, 0.3, 0.12, 0.32, 0.32, INDIGO)
txt(s, "FL", 0.3, 0.12, 0.32, 0.32, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 0.68, 0.14, 2.5, 0.28, size=12, bold=True, color=INDIGO)
nav_items2 = [("🏠 Home",False),("📚 My Courses",True),("🏆 Certificates",False)]
for i,(lbl,active) in enumerate(nav_items2):
    col = INDIGO if active else GRAY
    txt(s, lbl, 5.5 + i*2.0, 0.16, 1.8, 0.25, size=11, bold=active, color=col)
    if active:
        rect(s, 5.5 + i*2.0, 0.52, 1.8, 0.03, INDIGO)

txt(s, "My Courses", 0.5, 0.72, 6.0, 0.5, size=22, bold=True, color=DARK)
txt(s, "Manage and track all your enrolled courses", 0.5, 1.25, 6.0, 0.3, size=11, color=GRAY)
rect(s, 11.0, 0.72, 2.1, 0.42, INDIGO)
txt(s, "+ Add Course", 11.0, 0.75, 2.1, 0.36, size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

all_courses = [
    ("💻","Basics of DSA","YouTube",75,INDIGO,"In Progress"),
    ("🐍","Python for Beginners","freeCodeCamp",100,EMERALD,"Completed"),
    ("☁️","AWS Cloud Practitioner","AWS Learn",40,AMBER,"In Progress"),
    ("🎨","UI/UX Design Fundamentals","Coursera",0,PINK,"Not Started"),
    ("⚡","JavaScript ES6+","YouTube",100,EMERALD,"Completed"),
]
badge_colors = {
    "In Progress": (RGBColor(0xFF,0xF3,0xE0), AMBER),
    "Completed":   (RGBColor(0xE8,0xF5,0xE9), EMERALD),
    "Not Started": (RGBColor(0xF3,0xE5,0xF5), PINK),
}
for i, (icon,title,plat,pct_v,col,status) in enumerate(all_courses):
    row = i // 3
    ci  = i % 3
    bx  = 0.4 + ci * 4.3
    by  = 1.65 + row * 2.75
    card(s, bx, by, 4.0, 2.55)
    # icon bg
    rect(s, bx+0.2, by+0.15, 0.45, 0.42, RGBColor(0xF0,0xF0,0xFF))
    txt(s, icon, bx+0.2, by+0.15, 0.45, 0.42, size=18, color=WHITE, align=PP_ALIGN.CENTER)
    # badge
    bg_b, fg_b = badge_colors[status]
    rect(s, bx+2.5, by+0.15, 1.3, 0.28, bg_b)
    txt(s, status.upper(), bx+2.5, by+0.17, 1.3, 0.24, size=8, bold=True, color=fg_b, align=PP_ALIGN.CENTER)
    txt(s, title, bx+0.2, by+0.68, 3.6, 0.35, size=12, bold=True, color=DARK)
    txt(s, "📍 " + plat, bx+0.2, by+1.05, 3.6, 0.25, size=10, color=GRAY)
    progress_bar(s, bx+0.2, by+1.38, 3.6, pct_v, col, RGBColor(0xF0,0xF0,0xF0), h=0.08)
    txt(s, f"{pct_v}%", bx+3.4, by+1.28, 0.5, 0.25, size=10, bold=True, color=INDIGO, align=PP_ALIGN.RIGHT)
    rect(s, bx+0.2, by+1.58, 1.7, 0.32, INDIGO)
    txt(s, "Continue" if status != "Completed" else "👁 View",
        bx+0.2, by+1.6, 1.7, 0.28, size=10, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    rect(s, bx+2.05, by+1.58, 1.65, 0.32, LIGHT_BG)
    txt(s, "Update", bx+2.05, by+1.6, 1.65, 0.28, size=10, color=DARK, align=PP_ALIGN.CENTER)

txt(s, "DASHBOARD  ·  My Courses Tab  ·  5 courses shown", 0.4, 7.15, 10.0, 0.3, size=11, bold=True, color=INDIGO)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 7 – Certificates Tab
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, LIGHT_BG)
slide_label(s, "Screen 6 of 6", GRAY)

rect(s, 0, 0, 13.33, 0.55, WHITE)
rect(s, 0, 0.53, 13.33, 0.02, RGBColor(0xE9,0xEC,0xEF))
rect(s, 0.3, 0.12, 0.32, 0.32, INDIGO)
txt(s, "FL", 0.3, 0.12, 0.32, 0.32, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 0.68, 0.14, 2.5, 0.28, size=12, bold=True, color=INDIGO)
nav_items3 = [("🏠 Home",False),("📚 My Courses",False),("🏆 Certificates",True)]
for i,(lbl,active) in enumerate(nav_items3):
    col = INDIGO if active else GRAY
    txt(s, lbl, 5.5 + i*2.0, 0.16, 1.8, 0.25, size=11, bold=active, color=col)
    if active:
        rect(s, 5.5 + i*2.0, 0.52, 1.8, 0.03, INDIGO)

txt(s, "Certificates Vault", 0.5, 0.72, 6.0, 0.5, size=22, bold=True, color=DARK)
txt(s, "Your earned certificates, all in one place", 0.5, 1.25, 6.0, 0.3, size=11, color=GRAY)
rect(s, 10.5, 0.72, 2.6, 0.42, INDIGO)
txt(s, "📤 Upload Certificate", 10.5, 0.75, 2.6, 0.36, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

cert_data = [
    ("🐍","Python for Beginners","Programming","Jan 10, 2026"),
    ("⚡","JavaScript ES6+","Web Development","Dec 28, 2025"),
]
for i,(icon,title,domain,date) in enumerate(cert_data):
    bx = 0.5 + i*4.5
    card(s, bx, 1.75, 4.0, 4.5)
    # top gradient bar
    rect(s, bx, 1.75, 4.0, 0.08, INDIGO)
    # circle icon
    rect(s, bx+1.25, 2.05, 1.5, 1.5, INDIGO)
    txt(s, icon, bx+1.25, 2.05, 1.5, 1.5, size=36, color=WHITE, align=PP_ALIGN.CENTER)
    txt(s, title, bx+0.2, 3.72, 3.6, 0.45, size=14, bold=True, color=DARK, align=PP_ALIGN.CENTER)
    txt(s, "🏷 " + domain, bx+0.2, 4.2, 3.6, 0.3, size=11, color=GRAY, align=PP_ALIGN.CENTER)
    rect(s, bx+0.2, 4.62, 1.7, 0.38, INDIGO)
    txt(s, "👁 View", bx+0.2, 4.64, 1.7, 0.34, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    rect(s, bx+2.1, 4.62, 1.7, 0.38, LIGHT_BG)
    txt(s, "📥 Download", bx+2.1, 4.64, 1.7, 0.34, size=11, color=DARK, align=PP_ALIGN.CENTER)
    rect(s, bx, 5.1, 4.0, 0.02, RGBColor(0xF0,0xF0,0xF0))
    txt(s, "Completed: " + date, bx+0.2, 5.15, 3.6, 0.28, size=10, color=GRAY, align=PP_ALIGN.CENTER)

# Empty state hint (right side)
card(s, 9.3, 1.75, 3.7, 4.5, RGBColor(0xF8,0xF9,0xFF))
txt(s, "📜", 9.3, 2.5, 3.7, 0.8, size=36, color=GRAY, align=PP_ALIGN.CENTER)
txt(s, "Upload More\nCertificates", 9.3, 3.4, 3.7, 0.7, size=14, bold=True, color=GRAY, align=PP_ALIGN.CENTER)
txt(s, "PDF files only\nSecure storage", 9.3, 4.2, 3.7, 0.55, size=11, color=GRAY, align=PP_ALIGN.CENTER)
rect(s, 9.6, 4.9, 3.1, 0.38, INDIGO)
txt(s, "📤 Upload Certificate", 9.6, 4.92, 3.1, 0.34, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

txt(s, "DASHBOARD  ·  Certificates Vault Tab", 0.4, 7.15, 8.0, 0.3, size=11, bold=True, color=INDIGO)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 8 – Add Course Modal
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, LIGHT_BG)
slide_label(s, "Feature: Add Course Modal", GRAY)

# Dimmed dashboard bg hint
rect(s, 0, 0, 13.33, 7.5, RGBColor(0xE8,0xEA,0xF0))
txt(s, "Dashboard (dimmed)", 0.5, 0.3, 5.0, 0.4, size=12, color=GRAY, italic=True)

# Modal overlay
rect(s, 0, 0, 13.33, 7.5, RGBColor(0x00,0x00,0x00))  # dark overlay
# re-draw as semi-transparent hint
rect(s, 3.2, 0.6, 6.9, 6.3, WHITE)
# modal box
card(s, 3.2, 0.6, 6.9, 6.3, WHITE)

txt(s, "Add New Course", 3.6, 0.85, 5.5, 0.5, size=20, bold=True, color=DARK)
txt(s, "×", 9.6, 0.82, 0.4, 0.4, size=22, color=GRAY, align=PP_ALIGN.CENTER)

modal_fields = [
    ("Course Title *", "e.g. React Complete Course", 1.65),
    ("Platform *",     "e.g. YouTube, Coursera",    2.55),
    ("Course URL",     "https://...",                3.45),
    ("Total Lessons *","e.g. 25",                   4.35),
]
for label, ph, ty in modal_fields:
    txt(s, label, 3.6, ty, 6.0, 0.28, size=11, bold=True, color=DARK)
    card(s, 3.6, ty+0.3, 6.2, 0.4)
    txt(s, ph, 3.75, ty+0.35, 5.9, 0.3, size=11, color=GRAY)

rect(s, 3.6, 5.3, 6.2, 0.5, INDIGO)
txt(s, "Add Course", 3.6, 5.33, 6.2, 0.44, size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# Annotations
annots = [
    (10.4, 1.55, "Required field\nvalidation"),
    (10.4, 3.35, "URL stored\nfor reference"),
    (10.4, 5.2,  "Adds card to\ngrid instantly"),
]
for ax, ay, atxt in annots:
    rect(s, ax, ay, 2.6, 0.55, RGBColor(0xFF,0xF3,0xE0))
    txt(s, atxt, ax+0.1, ay+0.05, 2.4, 0.45, size=10, color=AMBER)

txt(s, "ADD COURSE MODAL  ·  Dynamic course creation with instant grid update", 0.4, 7.15, 12.0, 0.3, size=11, bold=True, color=INDIGO)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 9 – Tech Stack & Features Summary
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, DARK_NAV)
rect(s, 0, 0, 0.12, 7.5, INDIGO)
slide_label(s, "Tech Overview", RGBColor(0xA5,0xB4,0xFC))

txt(s, "Demo Tech Stack & Features", 0.5, 0.2, 12.0, 0.55, size=26, bold=True, color=WHITE)
txt(s, "What powers the presentation_demo.html", 0.5, 0.8, 10.0, 0.35, size=13, color=RGBColor(0xA5,0xB4,0xFC), italic=True)
rect(s, 0.5, 1.22, 12.3, 0.05, INDIGO)

tech_cols = [
    ("🌐 Frontend", INDIGO, [
        "Pure HTML5 — semantic markup",
        "CSS3 — flexbox, grid, animations",
        "Vanilla JavaScript ES6+",
        "CSS custom properties (variables)",
        "Responsive — mobile-first media queries",
        "Google Fonts (Inter)",
    ]),
    ("⚙️ Logic", EMERALD, [
        "Page router — showPage() function",
        "Mock auth — any credentials accepted",
        "Dynamic course card rendering",
        "Progress % calculation",
        "Add Course modal with validation",
        "Toast notification system",
    ]),
    ("📱 UI Screens", AMBER, [
        "Home / Landing page",
        "Login page (pre-filled demo)",
        "Sign Up page (with validation)",
        "Dashboard — Home tab",
        "Dashboard — My Courses tab",
        "Dashboard — Certificates tab",
    ]),
]
for i,(title,col,pts) in enumerate(tech_cols):
    bx = 0.4 + i*4.3
    rect(s, bx, 1.4, 4.0, 5.8, RGBColor(0x2D,0x27,0x6B))
    rect(s, bx, 1.4, 4.0, 0.08, col)
    txt(s, title, bx+0.2, 1.52, 3.6, 0.4, size=14, bold=True, color=col)
    rect(s, bx+0.2, 1.95, 3.5, 0.04, RGBColor(0x3D,0x37,0x8B))
    for j,pt in enumerate(pts):
        txt(s, "▸  " + pt, bx+0.2, 2.1 + j*0.75, 3.6, 0.65, size=12, color=RGBColor(0xC7,0xD2,0xFE))

txt(s, "Zero dependencies  ·  No backend  ·  Single HTML file  ·  Open in any browser",
    0.5, 7.1, 12.3, 0.3, size=11, color=RGBColor(0x6B,0x72,0x80), italic=True, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 10 – Thank You / How to Run
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, DARK_NAV)
rect(s, 0, 0, 0.12, 7.5, EMERALD)
rect(s, 13.21, 0, 0.12, 7.5, INDIGO)

txt(s, "Thank You", 1.0, 1.0, 11.3, 1.3, size=54, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
rect(s, 3.8, 2.45, 5.7, 0.08, EMERALD)
txt(s, "FreeLearn LMS  ·  Demo Presentation", 1.0, 2.65, 11.3, 0.45,
    size=16, color=RGBColor(0xA5,0xB4,0xFC), align=PP_ALIGN.CENTER, italic=True)

# How to run box
card(s, 1.5, 3.3, 10.3, 2.5, RGBColor(0x2D,0x27,0x6B))
rect(s, 1.5, 3.3, 10.3, 0.08, EMERALD)
txt(s, "▶  How to Run the Demo", 1.8, 3.45, 9.5, 0.4, size=14, bold=True, color=EMERALD)
steps = [
    "1.  Open  presentation_demo.html  in any modern browser (Chrome, Edge, Firefox)",
    "2.  Click  'View Demo Dashboard'  on the Home page  —  or navigate via the nav links",
    "3.  Login with  demo@freelearmlms.com / demo1234  (or any credentials)",
    "4.  Explore: Home tab → My Courses → Certificates → Add Course modal",
]
for i,step in enumerate(steps):
    txt(s, step, 1.8, 3.95 + i*0.45, 9.7, 0.38, size=12, color=RGBColor(0xC7,0xD2,0xFE))

# Bottom links
links = [
    ("🔗 GitHub", "github.com/Prasad-032/FREE-LEARN-LMS"),
    ("☁️ Deployed", "Render Platform"),
    ("🗄️ Database", "Turso DB"),
    ("🛠️ IDE", "KIRO IDE"),
]
for i,(icon,val) in enumerate(links):
    bx = 1.5 + i*2.85
    rect(s, bx, 6.1, 2.6, 0.9, RGBColor(0x25,0x20,0x5A))
    txt(s, icon, bx+0.15, 6.18, 0.5, 0.35, size=14, color=EMERALD)
    txt(s, val, bx+0.65, 6.22, 1.85, 0.3, size=10, color=WHITE)

# ── Save ───────────────────────────────────────────────────────────────────
prs.save("FreeLearn_Demo_Presentation.pptx")
print("Saved: FreeLearn_Demo_Presentation.pptx")
