from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

# ── Palette ────────────────────────────────────────────────────────────────
INDIGO   = RGBColor(0x43, 0x18, 0xFF)
EMERALD  = RGBColor(0x10, 0xB9, 0x81)
AMBER    = RGBColor(0xF5, 0x9E, 0x0B)
PINK     = RGBColor(0xEC, 0x48, 0x99)
DARK_BG  = RGBColor(0x1E, 0x1B, 0x4B)
MID_BG   = RGBColor(0x2D, 0x27, 0x6B)
DEEP     = RGBColor(0x25, 0x20, 0x5A)
WHITE    = RGBColor(0xFF, 0xFF, 0xFF)
DARK     = RGBColor(0x1A, 0x1A, 0x1A)
GRAY     = RGBColor(0x8F, 0x9B, 0xBA)
LIGHT    = RGBColor(0xC7, 0xD2, 0xFE)
SOFT     = RGBColor(0xA5, 0xB4, 0xFC)
CARD     = RGBColor(0x2D, 0x27, 0x6B)

# ── Helpers ────────────────────────────────────────────────────────────────
def rect(slide, l, t, w, h, rgb):
    s = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    s.line.fill.background()
    s.fill.solid()
    s.fill.fore_color.rgb = rgb
    return s

def box(slide, l, t, w, h, fill=RGBColor(0x2D,0x27,0x6B), border=None):
    s = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if border:
        s.line.color.rgb = border
        s.line.width = Pt(0.75)
    else:
        s.line.fill.background()
    return s

def txt(slide, text, l, t, w, h, size=13, bold=False, color=WHITE,
        align=PP_ALIGN.LEFT, italic=False):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tb.word_wrap = True
    tf = tb.text_frame
    tf.word_wrap = True
    p  = tf.paragraphs[0]
    p.alignment = align
    r  = p.add_run()
    r.text        = text
    r.font.size   = Pt(size)
    r.font.bold   = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return tb

def slide_header(slide, title, subtitle=None):
    """Dark header band with title + optional subtitle."""
    rect(slide, 0, 0, 13.33, 1.15, DARK_BG)
    rect(slide, 0, 0, 0.14, 1.15, EMERALD)
    txt(slide, title, 0.4, 0.1, 12.5, 0.65, size=30, bold=True, color=WHITE)
    if subtitle:
        txt(slide, subtitle, 0.4, 0.75, 12.5, 0.35, size=13,
            color=SOFT, italic=True)

def accent_card(slide, l, t, w, h, accent_color=INDIGO, fill=CARD):
    box(slide, l, t, w, h, fill)
    rect(slide, l, t, 0.1, h, accent_color)

def bullet_lines(slide, items, l, t, w, line_h=0.52, size=12,
                 color=LIGHT, dot_color=EMERALD):
    for i, item in enumerate(items):
        ty = t + i * line_h
        rect(slide, l, ty + line_h/2 - 0.04, 0.12, 0.08, dot_color)
        txt(slide, item, l + 0.22, ty, w - 0.22, line_h, size=size, color=color)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 – Introduction
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, DARK_BG)
rect(s, 0, 0, 0.14, 7.5, EMERALD)
rect(s, 13.19, 0, 0.14, 7.5, INDIGO)

# Slide number pill
box(s, 11.8, 0.18, 1.3, 0.38, INDIGO)
txt(s, "Slide  1 / 4", 11.8, 0.2, 1.3, 0.34, size=10, bold=True,
    color=WHITE, align=PP_ALIGN.CENTER)

# Logo + title
box(s, 0.45, 0.3, 0.55, 0.55, EMERALD)
txt(s, "FL", 0.45, 0.3, 0.55, 0.55, size=18, bold=True,
    color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 1.1, 0.32, 5.0, 0.5, size=22, bold=True, color=WHITE)

rect(s, 0.45, 1.05, 12.4, 0.06, EMERALD)

txt(s, "Introduction", 0.45, 1.2, 12.0, 0.7,
    size=36, bold=True, color=WHITE)
txt(s, "What is FreeLearn LMS and why does it exist?",
    0.45, 1.95, 10.0, 0.4, size=14, color=SOFT, italic=True)

# ── Three columns ──────────────────────────────────────────────────────────
cols = [
    (INDIGO,  "🎯  Problem",
     ["Self-learners juggle multiple free platforms",
      "No unified progress tracking exists",
      "Certificates scattered across providers",
      "No streak or motivation system",
      "Hard to measure overall learning growth"]),
    (EMERALD, "💡  Solution",
     ["Single dashboard for all free courses",
      "Manual lesson-by-lesson progress tracking",
      "Certificate vault — upload & store PDFs",
      "Streak system to build daily habits",
      "Admin panel for platform oversight"]),
    (AMBER,   "👥  Target Users",
     ["Students & self-directed learners",
      "Professionals upskilling on free platforms",
      "YouTube / Coursera / AWS Learn users",
      "Anyone tracking free online education",
      "Admins managing learner communities"]),
]
for i, (col, heading, pts) in enumerate(cols):
    bx = 0.4 + i * 4.3
    accent_card(s, bx, 2.55, 4.1, 4.65, col)
    txt(s, heading, bx + 0.28, 2.65, 3.7, 0.45, size=14, bold=True, color=col)
    rect(s, bx + 0.28, 3.15, 3.6, 0.05, col)
    bullet_lines(s, pts, bx + 0.28, 3.28, 3.7, line_h=0.5,
                 size=12, color=LIGHT, dot_color=col)

txt(s, "Platform-independent  ·  Privacy-respecting  ·  No content hosting",
    0.45, 7.18, 12.4, 0.28, size=10, color=GRAY,
    italic=True, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 – Algorithms Used
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, DARK_BG)
rect(s, 0, 0, 0.14, 7.5, INDIGO)
rect(s, 13.19, 0, 0.14, 7.5, EMERALD)

box(s, 11.8, 0.18, 1.3, 0.38, INDIGO)
txt(s, "Slide  2 / 4", 11.8, 0.2, 1.3, 0.34, size=10, bold=True,
    color=WHITE, align=PP_ALIGN.CENTER)

box(s, 0.45, 0.3, 0.55, 0.55, EMERALD)
txt(s, "FL", 0.45, 0.3, 0.55, 0.55, size=18, bold=True,
    color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 1.1, 0.32, 5.0, 0.5, size=22, bold=True, color=WHITE)

rect(s, 0.45, 1.05, 12.4, 0.06, INDIGO)
txt(s, "Algorithms Used", 0.45, 1.2, 12.0, 0.7, size=36, bold=True, color=WHITE)
txt(s, "Core logic and computational methods powering the platform",
    0.45, 1.95, 10.0, 0.4, size=14, color=SOFT, italic=True)

algos = [
    (INDIGO,  "🔐  Password Hashing  (PBKDF2-SHA256)",
     "Werkzeug generate_password_hash / check_password_hash.\n"
     "Salted PBKDF2-SHA256 — brute-force resistant. O(1) verify time."),
    (EMERALD, "📈  Progress Calculation",
     "completion% = (completed_lessons ÷ total_lessons) × 100\n"
     "Status auto-transitions: Not Started → In Progress → Completed."),
    (AMBER,   "🔥  Streak Tracking",
     "Compares last_activity_date with today's date.\n"
     "Increments current_streak; resets on missed day. Longest streak persisted."),
    (PINK,    "📂  Secure File Upload  (Certificate Vault)",
     "Werkzeug secure_filename() sanitises input path.\n"
     "Timestamped unique name: userID_name_YYYYMMDDHHMMSS.pdf. PDF-only MIME check."),
    (RGBColor(0x06,0xB6,0xD4), "🛡️  Role-Based Access Control  (RBAC)",
     "admin_required decorator checks X-User-ID header against DB.\n"
     "Roles: user | admin | super_admin. Unauthorised → HTTP 401 / 403."),
    (RGBColor(0x8B,0x5C,0xF6), "📊  Completion Rate  (Admin Analytics)",
     "rate = (Σ completed_lessons ÷ Σ total_lessons) × 100\n"
     "Aggregated per-user in admin dashboard via SQL SUM / COUNT."),
]
for i, (col, title, desc) in enumerate(algos):
    row = i // 3
    ci  = i % 3
    bx  = 0.35 + ci * 4.3
    by  = 2.55 + row * 2.35
    accent_card(s, bx, by, 4.1, 2.15, col)
    txt(s, title, bx + 0.28, by + 0.12, 3.7, 0.42, size=12, bold=True, color=col)
    rect(s, bx + 0.28, by + 0.58, 3.6, 0.04, col)
    txt(s, desc,  bx + 0.28, by + 0.7,  3.7, 1.3,  size=11, color=LIGHT)

txt(s, "All algorithms run server-side (Python / Flask) — frontend receives only computed results",
    0.45, 7.18, 12.4, 0.28, size=10, color=GRAY,
    italic=True, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 – Tools and Technologies Used
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, DARK_BG)
rect(s, 0, 0, 0.14, 7.5, AMBER)
rect(s, 13.19, 0, 0.14, 7.5, INDIGO)

box(s, 11.8, 0.18, 1.3, 0.38, AMBER)
txt(s, "Slide  3 / 4", 11.8, 0.2, 1.3, 0.34, size=10, bold=True,
    color=DARK, align=PP_ALIGN.CENTER)

box(s, 0.45, 0.3, 0.55, 0.55, EMERALD)
txt(s, "FL", 0.45, 0.3, 0.55, 0.55, size=18, bold=True,
    color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 1.1, 0.32, 5.0, 0.5, size=22, bold=True, color=WHITE)

rect(s, 0.45, 1.05, 12.4, 0.06, AMBER)
txt(s, "Tools & Technologies Used", 0.45, 1.2, 12.0, 0.7, size=34, bold=True, color=WHITE)
txt(s, "Full-stack breakdown — backend, frontend, database, deployment and IDE",
    0.45, 1.95, 11.0, 0.4, size=14, color=SOFT, italic=True)

tool_groups = [
    (INDIGO,  "🐍  Backend",
     ["Python 3  —  core language",
      "Flask 3.1  —  web framework & routing",
      "Werkzeug  —  password hashing, secure uploads",
      "Flask-CORS  —  cross-origin request support",
      "libsql-client  —  Turso DB driver (libSQL)"]),
    (EMERALD, "🌐  Frontend",
     ["HTML5  —  semantic page markup",
      "CSS3  —  flexbox, grid, animations",
      "Vanilla JavaScript ES6+  —  no framework",
      "Fetch API  —  REST calls to Flask backend",
      "LocalStorage  —  client-side session state"]),
    (AMBER,   "🗄️  Database",
     ["SQLite  —  local development database",
      "Turso DB (libSQL)  —  production cloud DB",
      "MySQL  —  optional enterprise variant",
      "Tables: users · courses · certificates · streaks"]),
    (PINK,    "☁️  Deployment & DevOps",
     ["Render  —  frontend + backend hosting platform",
      "Turso DB  —  serverless distributed SQL (prod)",
      "GitHub  —  version control & CI/CD pipeline",
      "Procfile  —  Render start command config",
      "KIRO IDE  —  AI-assisted development environment"]),
]
for i, (col, heading, pts) in enumerate(tool_groups):
    row = i // 2
    ci  = i % 2
    bx  = 0.35 + ci * 6.5
    by  = 2.55 + row * 2.45
    accent_card(s, bx, by, 6.2, 2.25, col)
    txt(s, heading, bx + 0.28, by + 0.12, 5.7, 0.42, size=14, bold=True, color=col)
    rect(s, bx + 0.28, by + 0.58, 5.6, 0.05, col)
    bullet_lines(s, pts, bx + 0.28, by + 0.72, 5.7,
                 line_h=0.32, size=12, color=LIGHT, dot_color=col)

txt(s, "Render (frontend deployment)  ·  Turso DB (database)  ·  GitHub (version control)  ·  KIRO IDE (development)",
    0.45, 7.18, 12.4, 0.28, size=10, color=GRAY,
    italic=True, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 – Recommendations
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.33, 7.5, DARK_BG)
rect(s, 0, 0, 0.14, 7.5, PINK)
rect(s, 13.19, 0, 0.14, 7.5, EMERALD)

box(s, 11.8, 0.18, 1.3, 0.38, PINK)
txt(s, "Slide  4 / 4", 11.8, 0.2, 1.3, 0.34, size=10, bold=True,
    color=WHITE, align=PP_ALIGN.CENTER)

box(s, 0.45, 0.3, 0.55, 0.55, EMERALD)
txt(s, "FL", 0.45, 0.3, 0.55, 0.55, size=18, bold=True,
    color=WHITE, align=PP_ALIGN.CENTER)
txt(s, "FreeLearn LMS", 1.1, 0.32, 5.0, 0.5, size=22, bold=True, color=WHITE)

rect(s, 0.45, 1.05, 12.4, 0.06, PINK)
txt(s, "Recommendations", 0.45, 1.2, 12.0, 0.7, size=36, bold=True, color=WHITE)
txt(s, "Future improvements and best practices for the next version",
    0.45, 1.95, 11.0, 0.4, size=14, color=SOFT, italic=True)

recs = [
    (INDIGO,  "🔑  JWT Authentication",
     "Replace localStorage user_id with signed JWT tokens.\n"
     "Prevents session hijacking and enables stateless, scalable auth."),
    (EMERALD, "📱  Progressive Web App  (PWA)",
     "Add service worker + manifest.json for mobile install.\n"
     "Enables offline progress tracking without internet."),
    (AMBER,   "🤖  AI Course Recommendations",
     "Integrate an LLM-based engine to suggest free courses\n"
     "based on completed topics and the user's learning goals."),
    (PINK,    "📧  Email Notifications",
     "Send streak reminders and completion emails via SendGrid.\n"
     "Improves learner retention and daily engagement rates."),
    (RGBColor(0x06,0xB6,0xD4), "🧪  Automated Testing & CI",
     "Add pytest unit tests for all Flask route blueprints.\n"
     "GitHub Actions pipeline to catch regressions before Render deploy."),
    (RGBColor(0x8B,0x5C,0xF6), "🌍  Multi-language  (i18n)",
     "Implement internationalisation in the frontend.\n"
     "Broadens accessibility and reach to regional learners worldwide."),
]
for i, (col, title, desc) in enumerate(recs):
    row = i // 3
    ci  = i % 3
    bx  = 0.35 + ci * 4.3
    by  = 2.55 + row * 2.3
    accent_card(s, bx, by, 4.1, 2.1, col)
    txt(s, title, bx + 0.28, by + 0.12, 3.7, 0.42, size=12, bold=True, color=col)
    rect(s, bx + 0.28, by + 0.58, 3.6, 0.04, col)
    txt(s, desc,  bx + 0.28, by + 0.7,  3.7, 1.25, size=11, color=LIGHT)

txt(s, "Prioritise JWT auth and PWA support for the next sprint — highest impact, lowest effort",
    0.45, 7.18, 12.4, 0.28, size=10, color=GRAY,
    italic=True, align=PP_ALIGN.CENTER)

# ── Save ───────────────────────────────────────────────────────────────────
prs.save("FreeLearn_4Slide_Presentation.pptx")
print("Saved: FreeLearn_4Slide_Presentation.pptx")
