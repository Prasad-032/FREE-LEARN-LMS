from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

# ── Color Palette ──────────────────────────────────────────────────────────────
INDIGO      = RGBColor(0x4F, 0x46, 0xE5)   # primary
EMERALD     = RGBColor(0x10, 0xB9, 0x81)   # accent
DARK_BG     = RGBColor(0x1E, 0x1B, 0x4B)   # slide background
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY  = RGBColor(0xE0, 0xE7, 0xFF)
AMBER       = RGBColor(0xF5, 0x9E, 0x0B)
DARK_TEXT   = RGBColor(0x1F, 0x29, 0x37)

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

BLANK = prs.slide_layouts[6]   # completely blank

# ── Helpers ────────────────────────────────────────────────────────────────────
def add_rect(slide, l, t, w, h, fill_rgb, alpha=None):
    shape = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    shape.line.fill.background()
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    return shape

def add_text(slide, text, l, t, w, h, size=18, bold=False, color=WHITE,
             align=PP_ALIGN.LEFT, wrap=True, italic=False):
    txb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    txb.word_wrap = wrap
    tf  = txb.text_frame
    tf.word_wrap = wrap
    p   = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size  = Pt(size)
    run.font.bold  = bold
    run.font.color.rgb = color
    run.font.italic = italic
    return txb

def bg(slide):
    add_rect(slide, 0, 0, 13.33, 7.5, DARK_BG)

def accent_bar(slide, y=0.55, h=0.06):
    add_rect(slide, 0, y, 13.33, h, INDIGO)

def slide_title(slide, title, subtitle=None):
    add_text(slide, title, 0.5, 0.15, 12.3, 0.55,
             size=28, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    accent_bar(slide)
    if subtitle:
        add_text(slide, subtitle, 0.5, 0.7, 12.3, 0.4,
                 size=14, color=LIGHT_GRAY, align=PP_ALIGN.LEFT, italic=True)

def bullet_box(slide, items, l, t, w, h, title=None, title_color=EMERALD):
    if title:
        add_text(slide, title, l, t, w, 0.35, size=14, bold=True, color=title_color)
        t += 0.38
        h -= 0.38
    box = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    box.word_wrap = True
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        run = p.add_run()
        run.text = item
        run.font.size  = Pt(13)
        run.font.color.rgb = WHITE
    return box

def card(slide, l, t, w, h, fill=RGBColor(0x2D, 0x27, 0x6B)):
    return add_rect(slide, l, t, w, h, fill)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 – Title / Introduction
# ══════════════════════════════════════════════════════════════════════════════
s1 = prs.slides.add_slide(BLANK)
bg(s1)
# big gradient-like left panel
add_rect(s1, 0, 0, 5.5, 7.5, RGBColor(0x2D, 0x27, 0x6B))
add_rect(s1, 0, 0, 0.12, 7.5, INDIGO)

add_text(s1, "FREE LEARN", 0.3, 1.2, 5.0, 0.8, size=36, bold=True, color=WHITE)
add_text(s1, "LMS", 0.3, 1.95, 5.0, 0.7, size=52, bold=True, color=EMERALD)
add_text(s1, "Learning Management System", 0.3, 2.75, 5.0, 0.45,
         size=16, color=LIGHT_GRAY, italic=True)
add_rect(s1, 0.3, 3.3, 2.5, 0.06, AMBER)
add_text(s1, "A platform for self-learners to organize,\ntrack, and manage their learning journey\nacross free online course platforms.", 0.3, 3.5, 5.0, 1.2, size=13, color=LIGHT_GRAY)
add_text(s1, "Presented by: Team FreeLearn", 0.3, 6.5, 5.0, 0.4, size=11, color=LIGHT_GRAY, italic=True)

# right side – feature pills
features = [
    ("📚", "Course Tracking"),
    ("🏆", "Certificates Vault"),
    ("📊", "Progress Analytics"),
    ("🔐", "Secure Auth"),
    ("👑", "Admin Dashboard"),
]
for i, (icon, label) in enumerate(features):
    ry = 1.0 + i * 1.1
    card(s1, 6.0, ry, 6.8, 0.85)
    add_text(s1, icon + "  " + label, 6.3, ry + 0.18, 6.3, 0.5, size=16, bold=True, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 – Introduction
# ══════════════════════════════════════════════════════════════════════════════
s2 = prs.slides.add_slide(BLANK)
bg(s2)
slide_title(s2, "Introduction", "What is FreeLearn LMS?")

add_text(s2, "FreeLearn LMS is a web-based Learning Management System designed for self-learners "
         "who consume free courses from platforms like YouTube, Google, Microsoft Learn, and more. "
         "It does NOT host content — it helps users track their own learning journey.",
         0.5, 1.0, 12.3, 1.0, size=14, color=LIGHT_GRAY)

cols = [
    ("Problem", ["Learners juggle multiple free platforms",
                 "No unified progress tracking",
                 "Certificates scattered across platforms",
                 "No motivation / streak system"]),
    ("Solution", ["Single dashboard for all courses",
                  "Manual progress tracking per lesson",
                  "Certificate vault (PDF upload)",
                  "Streak & analytics system"]),
    ("Target Users", ["Students & self-learners",
                      "Professionals upskilling",
                      "Anyone using free online courses",
                      "Admins managing learners"]),
]
for i, (title, pts) in enumerate(cols):
    cx = 0.4 + i * 4.3
    card(s2, cx, 2.1, 4.1, 4.8)
    add_text(s2, title, cx + 0.2, 2.2, 3.7, 0.4, size=15, bold=True, color=EMERALD)
    add_rect(s2, cx + 0.2, 2.65, 3.5, 0.05, INDIGO)
    for j, pt in enumerate(pts):
        add_text(s2, "▸  " + pt, cx + 0.2, 2.8 + j * 0.75, 3.7, 0.65, size=12, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 – Algorithms Used
# ══════════════════════════════════════════════════════════════════════════════
s3 = prs.slides.add_slide(BLANK)
bg(s3)
slide_title(s3, "Algorithms Used", "Core logic powering FreeLearn LMS")

algos = [
    ("🔐 Password Hashing\n(PBKDF2-SHA256)",
     "Werkzeug's generate_password_hash / check_password_hash.\nSalted PBKDF2-SHA256 — brute-force resistant."),
    ("📈 Progress Calculation",
     "completion% = (completed_lessons / total_lessons) × 100\nStatus auto-set: Not Started → In Progress → Completed."),
    ("🔥 Streak Tracking",
     "Compares last_activity_date with today.\nIncrements current_streak; resets on missed day.\nLongest streak persisted in DB."),
    ("📂 Secure File Upload\n(Certificate Vault)",
     "Werkzeug secure_filename() sanitises input.\nTimestamped unique filename: userID_name_YYYYMMDDHHMMSS.pdf\nOnly PDF MIME type accepted."),
    ("🛡️ Role-Based Access\nControl (RBAC)",
     "admin_required decorator checks X-User-ID header.\nRoles: user | admin | super_admin.\nUnauthorised requests return HTTP 401/403."),
    ("📊 Completion Rate\n(Admin Analytics)",
     "completion_rate = (Σ completed_lessons / Σ total_lessons) × 100\nAggregated per-user in admin dashboard."),
]
for i, (title, desc) in enumerate(algos):
    col = i % 3
    row = i // 3
    cx = 0.35 + col * 4.3
    cy = 1.1 + row * 2.85
    card(s3, cx, cy, 4.1, 2.6)
    add_text(s3, title, cx + 0.18, cy + 0.12, 3.75, 0.65, size=12, bold=True, color=EMERALD)
    add_rect(s3, cx + 0.18, cy + 0.78, 3.5, 0.04, INDIGO)
    add_text(s3, desc, cx + 0.18, cy + 0.9, 3.75, 1.55, size=11, color=LIGHT_GRAY)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 – Analysis
# ══════════════════════════════════════════════════════════════════════════════
s4 = prs.slides.add_slide(BLANK)
bg(s4)
slide_title(s4, "Analysis", "System design, data flow & complexity")

# Architecture flow
add_text(s4, "System Architecture & Data Flow", 0.5, 0.75, 12.0, 0.4,
         size=14, bold=True, color=EMERALD)

flow_items = ["User Browser\n(HTML/CSS/JS)", "REST API\n(Flask)", "Route Blueprints\n(Auth/Course/Cert)", "Database\n(SQLite / Turso)"]
flow_colors = [RGBColor(0x4F,0x46,0xE5), RGBColor(0x10,0xB9,0x81), RGBColor(0xF5,0x9E,0x0B), RGBColor(0xEF,0x44,0x44)]
for i, (label, col) in enumerate(zip(flow_items, flow_colors)):
    bx = 0.5 + i * 3.1
    add_rect(s4, bx, 1.2, 2.7, 1.0, col)
    add_text(s4, label, bx + 0.1, 1.3, 2.5, 0.8, size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    if i < 3:
        add_text(s4, "→", bx + 2.72, 1.55, 0.4, 0.4, size=20, bold=True, color=WHITE)

# Analysis table
headers = ["Module", "Method", "Time Complexity", "Notes"]
rows_data = [
    ["Auth – Login",       "Hash compare",       "O(1)",      "Constant-time hash check"],
    ["Course Progress",    "Arithmetic formula", "O(1)",      "Single DB update"],
    ["Streak Calc",        "Date comparison",    "O(1)",      "One DB read/write"],
    ["Admin – All Users",  "JOIN + COUNT",       "O(U × C)",  "U=users, C=courses"],
    ["Certificate Upload", "File I/O + INSERT",  "O(1)",      "Disk write + DB insert"],
]
col_widths = [2.8, 2.8, 2.4, 4.0]
col_starts = [0.5, 3.3, 6.1, 8.5]
header_y = 2.45
add_rect(s4, 0.5, header_y, 12.3, 0.38, INDIGO)
for j, (hdr, cw, cx) in enumerate(zip(headers, col_widths, col_starts)):
    add_text(s4, hdr, cx + 0.05, header_y + 0.04, cw - 0.1, 0.32,
             size=12, bold=True, color=WHITE)
for ri, row in enumerate(rows_data):
    ry = header_y + 0.42 + ri * 0.52
    fill = RGBColor(0x2D,0x27,0x6B) if ri % 2 == 0 else RGBColor(0x25,0x20,0x5A)
    add_rect(s4, 0.5, ry, 12.3, 0.5, fill)
    for j, (cell, cw, cx) in enumerate(zip(row, col_widths, col_starts)):
        add_text(s4, cell, cx + 0.05, ry + 0.08, cw - 0.1, 0.38, size=11, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 5 – Tools Used
# ══════════════════════════════════════════════════════════════════════════════
s5 = prs.slides.add_slide(BLANK)
bg(s5)
slide_title(s5, "Tools & Technologies Used", "Full stack breakdown")

tools = [
    ("🐍 Backend", [
        "Python 3 – core language",
        "Flask 3.1 – web framework",
        "Werkzeug – password hashing & file utils",
        "Flask-CORS – cross-origin support",
        "libsql-client – Turso DB driver",
    ], INDIGO),
    ("🌐 Frontend", [
        "HTML5 / CSS3 – markup & styling",
        "Vanilla JavaScript (ES6+)",
        "Fetch API – REST calls",
        "LocalStorage – session management",
        "Responsive design (no framework)",
    ], EMERALD),
    ("🗄️ Database", [
        "SQLite – local development DB",
        "Turso DB (libSQL) – production cloud DB",
        "MySQL – optional enterprise variant",
        "Schema: users, courses, certificates, streaks",
    ], AMBER),
    ("☁️ Deployment &\nDevOps", [
        "Render – frontend + backend hosting",
        "Turso DB – remote database (production)",
        "GitHub – version control & CI",
        "Procfile – Render start config",
        "KIRO IDE – development environment",
    ], RGBColor(0xEF,0x44,0x44)),
]
for i, (title, pts, col) in enumerate(tools):
    cx = 0.35 + (i % 2) * 6.45
    cy = 1.05 + (i // 2) * 3.05
    card(s5, cx, cy, 6.1, 2.8)
    add_rect(s5, cx, cy, 0.1, 2.8, col)
    add_text(s5, title, cx + 0.25, cy + 0.1, 5.6, 0.5, size=14, bold=True, color=col)
    for j, pt in enumerate(pts):
        add_text(s5, "•  " + pt, cx + 0.25, cy + 0.65 + j * 0.42, 5.6, 0.38, size=12, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 6 – Results
# ══════════════════════════════════════════════════════════════════════════════
s6 = prs.slides.add_slide(BLANK)
bg(s6)
slide_title(s6, "Results", "What was achieved")

# KPI cards
kpis = [
    ("5+", "Database\nTables"),
    ("4", "API\nBlueprints"),
    ("8", "Frontend\nPages"),
    ("3", "DB Variants\nSupported"),
]
for i, (val, label) in enumerate(kpis):
    cx = 0.4 + i * 3.1
    card(s6, cx, 0.85, 2.8, 1.5, RGBColor(0x2D,0x27,0x6B))
    add_rect(s6, cx, 0.85, 2.8, 0.08, INDIGO)
    add_text(s6, val, cx, 1.0, 2.8, 0.7, size=36, bold=True, color=EMERALD, align=PP_ALIGN.CENTER)
    add_text(s6, label, cx, 1.7, 2.8, 0.55, size=12, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

# Feature results
feat_cols = [
    ("✅ Functional Features", [
        "User registration & login (hashed passwords)",
        "Course add / list / delete / progress update",
        "Certificate upload, view & download (PDF)",
        "Admin dashboard with user & course stats",
        "Role-based access (user / admin / super_admin)",
        "Dark-mode responsive UI",
    ]),
    ("🚀 Deployment Results", [
        "Backend deployed on Render (Python web service)",
        "Turso DB connected as production database",
        "GitHub repo used for version control & deploy",
        "Environment variables secured (no hardcoded secrets)",
        "KIRO IDE used throughout development",
        "Procfile configured for Render auto-deploy",
    ]),
]
for i, (title, pts) in enumerate(feat_cols):
    cx = 0.4 + i * 6.45
    card(s6, cx, 2.55, 6.1, 4.6)
    add_text(s6, title, cx + 0.2, 2.65, 5.7, 0.45, size=13, bold=True, color=EMERALD)
    add_rect(s6, cx + 0.2, 3.12, 5.5, 0.05, INDIGO)
    for j, pt in enumerate(pts):
        add_text(s6, "▸  " + pt, cx + 0.2, 3.22 + j * 0.6, 5.7, 0.55, size=12, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 7 – Conclusion
# ══════════════════════════════════════════════════════════════════════════════
s7 = prs.slides.add_slide(BLANK)
bg(s7)
slide_title(s7, "Conclusion", "Summary of the project")

add_text(s7,
    "FreeLearn LMS successfully delivers a lightweight, privacy-respecting platform that empowers "
    "self-learners to take control of their education across any free online course provider.",
    0.5, 0.85, 12.3, 0.9, size=14, color=LIGHT_GRAY)

conclusions = [
    ("🎯 Goal Achieved",
     "Built a fully functional LMS with authentication, course management, "
     "certificate vault, and admin oversight — all without hosting any course content."),
    ("🏗️ Architecture",
     "Clean separation of concerns: Flask blueprints for routing, SQLite/Turso for persistence, "
     "and a pure HTML/JS frontend served by Flask — no heavy framework needed."),
    ("🔒 Security",
     "PBKDF2-SHA256 password hashing, role-based access control, secure file uploads, "
     "and environment-variable-based secrets ensure production-grade security."),
    ("☁️ Deployment",
     "Render hosts the full-stack app; Turso DB provides a serverless, globally distributed "
     "SQL database; GitHub enables CI/CD; KIRO IDE accelerated development."),
    ("📈 Scalability",
     "The multi-DB design (SQLite → MySQL → Turso) allows the system to scale from a "
     "local prototype to a cloud-native production deployment with minimal code changes."),
]
for i, (title, desc) in enumerate(conclusions):
    cy = 1.85 + i * 1.05
    add_rect(s7, 0.5, cy, 0.08, 0.85, EMERALD)
    add_text(s7, title, 0.75, cy, 3.5, 0.4, size=13, bold=True, color=EMERALD)
    add_text(s7, desc, 0.75, cy + 0.38, 11.8, 0.55, size=12, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 8 – Recommendation
# ══════════════════════════════════════════════════════════════════════════════
s8 = prs.slides.add_slide(BLANK)
bg(s8)
slide_title(s8, "Recommendations", "Future improvements & best practices")

recs = [
    ("🔑 JWT Authentication",
     "Replace localStorage user_id with signed JWT tokens to prevent session hijacking "
     "and enable stateless, scalable authentication."),
    ("📱 Progressive Web App",
     "Add a service worker and manifest.json to make FreeLearn installable on mobile "
     "devices and support offline progress tracking."),
    ("🤖 AI Course Suggestions",
     "Integrate an LLM-based recommendation engine that suggests free courses based on "
     "the user's completed topics and learning goals."),
    ("📧 Email Notifications",
     "Send streak reminders and course completion emails via SendGrid or AWS SES "
     "to improve learner retention and engagement."),
    ("🧪 Automated Testing",
     "Add pytest unit tests for all route blueprints and a CI pipeline (GitHub Actions) "
     "to catch regressions before deployment to Render."),
    ("🌍 Multi-language Support",
     "Implement i18n in the frontend to support regional learners and broaden "
     "the platform's accessibility and reach."),
]
for i, (title, desc) in enumerate(recs):
    col = i % 2
    row = i // 2
    cx = 0.4 + col * 6.45
    cy = 1.05 + row * 2.05
    card(s8, cx, cy, 6.1, 1.85)
    add_rect(s8, cx, cy, 6.1, 0.08, INDIGO)
    add_text(s8, title, cx + 0.2, cy + 0.15, 5.7, 0.42, size=13, bold=True, color=AMBER)
    add_text(s8, desc, cx + 0.2, cy + 0.6, 5.7, 1.1, size=12, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 9 – System Architecture Diagram
# ══════════════════════════════════════════════════════════════════════════════
s9 = prs.slides.add_slide(BLANK)
bg(s9)
slide_title(s9, "System Architecture", "End-to-end deployment overview")

# Layers
layers = [
    ("👤  User / Browser", "HTML5 · CSS3 · Vanilla JS · Fetch API", INDIGO, 0.85),
    ("⚙️  Backend (Render)", "Python · Flask 3.1 · Flask-CORS · Werkzeug · Blueprints", EMERALD, 2.35),
    ("🗄️  Database (Turso DB)", "libSQL (SQLite-compatible) · Tables: users, courses, certificates, streaks", AMBER, 3.85),
    ("🔧  DevOps", "GitHub (version control) · Render (hosting) · KIRO IDE (development) · Procfile", RGBColor(0xEF,0x44,0x44), 5.35),
]
for title, desc, col, ty in layers:
    add_rect(s9, 1.0, ty, 11.3, 1.1, RGBColor(0x2D,0x27,0x6B))
    add_rect(s9, 1.0, ty, 0.12, 1.1, col)
    add_text(s9, title, 1.3, ty + 0.08, 5.0, 0.42, size=14, bold=True, color=col)
    add_text(s9, desc, 1.3, ty + 0.55, 10.8, 0.45, size=12, color=LIGHT_GRAY)
    if ty < 5.35:
        add_text(s9, "▼", 6.4, ty + 1.12, 0.5, 0.3, size=14, bold=True, color=INDIGO, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 10 – Thank You / References
# ══════════════════════════════════════════════════════════════════════════════
s10 = prs.slides.add_slide(BLANK)
bg(s10)
add_rect(s10, 0, 0, 13.33, 7.5, DARK_BG)
add_rect(s10, 0, 0, 0.15, 7.5, EMERALD)
add_rect(s10, 13.18, 0, 0.15, 7.5, INDIGO)

add_text(s10, "Thank You", 1.0, 1.2, 11.3, 1.2, size=52, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_rect(s10, 3.5, 2.55, 6.3, 0.08, EMERALD)
add_text(s10, "FreeLearn LMS — Empowering Self-Learners", 1.0, 2.75, 11.3, 0.5,
         size=16, color=LIGHT_GRAY, align=PP_ALIGN.CENTER, italic=True)

refs = [
    ("🔗 GitHub Repository",   "github.com/Prasad-032/FREE-LEARN-LMS"),
    ("☁️ Frontend Deployment",  "Render  (render.com)"),
    ("🗄️ Database",             "Turso DB  (turso.tech)"),
    ("🛠️ IDE",                  "KIRO IDE"),
    ("📦 Key Libraries",        "Flask 3.1 · Werkzeug · libsql-client · Flask-CORS"),
]
for i, (label, val) in enumerate(refs):
    cy = 3.45 + i * 0.72
    add_text(s10, label + ":", 2.0, cy, 3.5, 0.55, size=13, bold=True, color=EMERALD)
    add_text(s10, val, 5.6, cy, 6.5, 0.55, size=13, color=WHITE)

# ── Save ───────────────────────────────────────────────────────────────────────
prs.save("FreeLearn_LMS_Presentation.pptx")
print("✅  Saved: FreeLearn_LMS_Presentation.pptx")
