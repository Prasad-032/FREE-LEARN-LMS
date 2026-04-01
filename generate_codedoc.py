from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(2.5)

# ── Helpers ────────────────────────────────────────────────────────────────
INDIGO  = (0x1E, 0x1B, 0x4B)
BLUE    = (0x43, 0x18, 0xFF)
GREEN   = (0x10, 0xB9, 0x81)
AMBER   = (0xF5, 0x9E, 0x0B)
GRAY    = (0x6B, 0x72, 0x80)
BLACK   = (0x1A, 0x1A, 0x1A)

def h1(text):
    p = doc.add_heading(text, level=1)
    for r in p.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(17)
        r.font.color.rgb = RGBColor(*INDIGO)
    return p

def h2(text):
    p = doc.add_heading(text, level=2)
    for r in p.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(13)
        r.font.color.rgb = RGBColor(*BLUE)
    return p

def h3(text):
    p = doc.add_heading(text, level=3)
    for r in p.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(*GREEN)
    return p

def para(text, size=11, bold=False, color=BLACK,
         align=WD_ALIGN_PARAGRAPH.JUSTIFY, italic=False):
    p = doc.add_paragraph()
    p.alignment = align
    r = p.add_run(text)
    r.font.name   = "Calibri"
    r.font.size   = Pt(size)
    r.font.bold   = bold
    r.font.italic = italic
    r.font.color.rgb = RGBColor(*color)
    p.paragraph_format.space_after = Pt(5)
    return p

def bullet(text, size=11, color=BLACK):
    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run(text)
    r.font.name  = "Calibri"
    r.font.size  = Pt(size)
    r.font.color.rgb = RGBColor(*color)
    p.paragraph_format.space_after = Pt(3)

def code(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name  = "Courier New"
    r.font.size  = Pt(9)
    r.font.color.rgb = RGBColor(0x1E, 0x1B, 0x4B)
    p.paragraph_format.left_indent  = Inches(0.4)
    p.paragraph_format.space_after  = Pt(2)
    p.paragraph_format.space_before = Pt(2)

def divider():
    p = doc.add_paragraph()
    r = p.add_run("─" * 90)
    r.font.size = Pt(7)
    r.font.color.rgb = RGBColor(0xC7, 0xD2, 0xFE)
    p.paragraph_format.space_after  = Pt(2)
    p.paragraph_format.space_before = Pt(2)

def table2(rows, hdr=("Field", "Description"), w1=4.5, w2=9.5):
    t = doc.add_table(rows=1, cols=2)
    t.style = "Table Grid"
    h = t.rows[0].cells
    for i, label in enumerate(hdr):
        h[i].text = label
        for r in h[i].paragraphs[0].runs:
            r.font.bold = True
            r.font.name = "Calibri"
            r.font.size = Pt(11)
    for c1, c2 in rows:
        row = t.add_row().cells
        row[0].text = c1
        row[1].text = c2
        for cell in row:
            for r in cell.paragraphs[0].runs:
                r.font.name = "Calibri"
                r.font.size = Pt(10)
    doc.add_paragraph()

def pb():
    doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# TITLE PAGE
# ══════════════════════════════════════════════════════════════════════════════
for _ in range(4): doc.add_paragraph()

tp = doc.add_paragraph()
tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = tp.add_run("FreeLearn LMS")
r.font.name = "Calibri"; r.font.size = Pt(30); r.font.bold = True
r.font.color.rgb = RGBColor(*INDIGO)

tp2 = doc.add_paragraph()
tp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = tp2.add_run("Code Documentation & Technical Paperwork")
r2.font.name = "Calibri"; r2.font.size = Pt(15); r2.font.italic = True
r2.font.color.rgb = RGBColor(*BLUE)

doc.add_paragraph()
divider()
doc.add_paragraph()

for label, val in [
    ("Document Type",   "Code Documentation / Technical Reference"),
    ("Project",         "FreeLearn LMS — Learning Management System"),
    ("Stack",           "Python · Flask · SQLite · Turso DB · HTML · CSS · JS"),
    ("Deployment",      "Render  |  Database: Turso DB  |  VCS: GitHub"),
    ("IDE",             "KIRO AI-assisted Development Environment"),
    ("Date",            "April 2026"),
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rl = p.add_run(f"{label}:  ")
    rl.font.bold = True; rl.font.name = "Calibri"; rl.font.size = Pt(11)
    rv = p.add_run(val)
    rv.font.name = "Calibri"; rv.font.size = Pt(11)

pb()

# ══════════════════════════════════════════════════════════════════════════════
# 1. PROJECT OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
h1("1.  Project Overview")
divider()
para(
    "FreeLearn LMS is a web-based Learning Management System built for self-learners who "
    "consume free courses from platforms such as YouTube, Google, Microsoft Learn, freeCodeCamp, "
    "and Coursera. The platform does not host any course content. Instead, it gives learners a "
    "single organized space to track their progress, store certificates, and stay motivated."
)

h2("1.1  Who It's For")
for pt in [
    "Students and self-directed learners using free online platforms.",
    "Professionals upskilling through free courses.",
    "Anyone who wants to track learning across multiple platforms in one place.",
    "Administrators managing and monitoring a group of learners.",
]:
    bullet(pt)

h2("1.2  Key Features")
table2([
    ("User Authentication",    "Secure signup and login with PBKDF2-SHA256 hashed passwords."),
    ("Course Management",      "Add, list, update progress, and delete courses from any platform."),
    ("Progress Tracking",      "Lesson-level manual tracking with automatic status transitions."),
    ("Certificate Vault",      "Upload, view, download, and delete PDF certificates."),
    ("Streak System",          "Daily learning habit tracking with current and longest streak."),
    ("Admin Dashboard",        "Super admin panel with platform-wide user, course, and cert stats."),
    ("Role-Based Access",      "Three roles: user, admin, super_admin with route-level enforcement."),
    ("Multi-DB Support",       "SQLite (local), Turso DB (production), MySQL (optional)."),
    ("Dark Mode",              "Toggle between light and dark themes on the login page."),
    ("Responsive Design",      "Works on desktop and mobile browsers without a JS framework."),
], hdr=("Feature", "Description"))
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 2. TECH STACK
# ══════════════════════════════════════════════════════════════════════════════
h1("2.  Tech Stack")
divider()
table2([
    ("Python 3",          "Core backend language"),
    ("Flask 3.1.2",       "Web framework — routing, blueprints, static file serving"),
    ("Werkzeug 3.1.5",    "Password hashing (PBKDF2-SHA256) and secure file utilities"),
    ("Flask-CORS 6.0.2",  "Cross-Origin Resource Sharing for frontend-backend communication"),
    ("libsql-client 0.3.1","Turso DB (libSQL) async HTTP driver"),
    ("aiohttp 3.13.3",    "Async HTTP client used internally by libsql-client"),
    ("SQLite",            "Local development database — zero configuration"),
    ("Turso DB (libSQL)", "Production cloud database — serverless, globally distributed"),
    ("MySQL",             "Optional enterprise database variant"),
    ("HTML5",             "Frontend page structure and semantic markup"),
    ("CSS3",              "Styling — flexbox, grid, animations, responsive design"),
    ("Vanilla JS (ES6+)", "Frontend logic — no framework, uses Fetch API"),
    ("Render",            "Cloud hosting platform for frontend and backend deployment"),
    ("GitHub",            "Version control and CI/CD pipeline"),
    ("KIRO IDE",          "AI-assisted development environment used throughout the project"),
], hdr=("Technology", "Purpose"))
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 3. PROJECT STRUCTURE
# ══════════════════════════════════════════════════════════════════════════════
h1("3.  Project Structure")
divider()
para("The repository is organized as follows:")

for line in [
    "freelearn-lms/",
    "├── backend/",
    "│   ├── app.py                   # Main Flask app — SQLite mode",
    "│   ├── app_mysql.py             # MySQL variant entry point",
    "│   ├── app_turso.py             # Turso DB variant (used in production)",
    "│   ├── models.py                # SQLite schema and connection helper",
    "│   ├── mysql_models.py          # MySQL schema",
    "│   ├── turso_models.py          # Turso DB connection and schema",
    "│   ├── config.py                # Centralised configuration",
    "│   ├── database.db              # SQLite database file (local only)",
    "│   ├── migrate_add_role.py      # Migration script — adds role column",
    "│   └── routes/",
    "│       ├── admin_routes.py      # Super admin API endpoints",
    "│       ├── sqlite_auth_routes.py",
    "│       ├── sqlite_course_routes.py",
    "│       ├── sqlite_certificate_routes.py",
    "│       ├── mysql_auth_routes.py",
    "│       ├── mysql_course_routes.py",
    "│       ├── mysql_certificate_routes.py",
    "│       ├── turso_auth_routes.py",
    "│       ├── turso_course_routes.py",
    "│       └── turso_certificate_routes.py",
    "├── frontend/",
    "│   ├── index.html               # Login page",
    "│   ├── signup.html              # Registration page",
    "│   ├── dashboard.html           # User dashboard",
    "│   ├── admin-dashboard.html     # Super admin panel",
    "│   ├── course-viewer.html       # In-app course viewer",
    "│   ├── course.html              # Course detail page",
    "│   ├── about.html               # About page",
    "│   ├── documentation.html       # User guide page",
    "│   ├── support.html             # Support page",
    "│   ├── css/",
    "│   │   └── style.css            # Global stylesheet",
    "│   └── js/",
    "│       ├── config.js            # API base URL (auto-detects local vs prod)",
    "│       ├── auth.js              # Login function",
    "│       ├── courses.js           # Course listing logic",
    "│       └── course_viewer.js     # Course viewer logic",
    "├── uploads/",
    "│   └── certificates/            # Uploaded PDF certificates",
    "├── requirements.txt             # Python dependencies",
    "├── Procfile                     # Render start command",
    "├── .gitignore",
    "└── README.md",
]:
    code(line)

doc.add_paragraph()
h2("Folder Responsibilities")
table2([
    ("backend/",          "All server-side Python code — Flask app, models, and route blueprints."),
    ("backend/routes/",   "Modular Flask Blueprints — one file per feature per database variant."),
    ("frontend/",         "All client-side HTML, CSS, and JavaScript files served by Flask."),
    ("frontend/js/",      "JavaScript modules for auth, course management, and API communication."),
    ("frontend/css/",     "Global stylesheet for all frontend pages."),
    ("uploads/certificates/", "Server-side storage for uploaded PDF certificate files."),
], hdr=("Folder / File", "Responsibility"))
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 4. SYSTEM ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
h1("4.  System Architecture")
divider()

h2("4.1  High-Level Architecture")
para(
    "FreeLearn LMS follows a three-tier architecture. The presentation layer consists of "
    "static HTML/CSS/JS files served directly by Flask. The application layer is a Python "
    "Flask backend with modular Blueprint-based routing. The data layer is either SQLite "
    "(local) or Turso DB (production)."
)

h2("4.2  Request Flow")
for step in [
    "1.  User opens a page in the browser (e.g. dashboard.html).",
    "2.  JavaScript calls the Flask REST API using the Fetch API.",
    "3.  config.js auto-detects the environment and sets the correct API_BASE_URL.",
    "4.  Flask routes the request to the appropriate Blueprint handler.",
    "5.  The Blueprint queries the database (SQLite or Turso DB).",
    "6.  A JSON response is returned to the frontend.",
    "7.  JavaScript updates the DOM with the received data.",
]:
    bullet(step)

h2("4.3  Architecture Diagram (Text)")
for line in [
    "┌─────────────────────────────────────────────────────────┐",
    "│                    User Browser                         │",
    "│         HTML5  ·  CSS3  ·  Vanilla JavaScript           │",
    "│              Fetch API  ·  LocalStorage                 │",
    "└──────────────────────┬──────────────────────────────────┘",
    "                       │  HTTP / REST (JSON)",
    "┌──────────────────────▼──────────────────────────────────┐",
    "│                Flask Backend (Python)                   │",
    "│  Blueprint: /auth  /courses  /certificates  /admin      │",
    "│  Werkzeug (hashing)  ·  Flask-CORS  ·  send_file()      │",
    "└──────────────────────┬──────────────────────────────────┘",
    "                       │  SQL Queries",
    "┌──────────────────────▼──────────────────────────────────┐",
    "│              Database Layer                             │",
    "│   SQLite (local dev)  ──OR──  Turso DB (production)     │",
    "│   Tables: users · courses · certificates · streaks      │",
    "└─────────────────────────────────────────────────────────┘",
]:
    code(line)

h2("4.4  Deployment Architecture")
table2([
    ("Render",    "Hosts the Flask web service. Runs: python backend/app_turso.py via Procfile."),
    ("Turso DB",  "Serverless libSQL cloud database. Connected via HTTPS using libsql-client."),
    ("GitHub",    "Source code repository. Render auto-deploys on push to main branch."),
    ("KIRO IDE",  "Development environment used to write, test, and debug the codebase."),
], hdr=("Platform", "Role"))
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 5. SETUP & INSTALLATION
# ══════════════════════════════════════════════════════════════════════════════
h1("5.  Setup & Installation")
divider()

h2("5.1  Requirements")
table2([
    ("Python",      "3.10 or higher"),
    ("pip",         "Latest version recommended"),
    ("Git",         "For cloning the repository"),
    ("Browser",     "Chrome, Edge, or Firefox (modern version)"),
    ("Turso CLI",   "Optional — only needed to manage the Turso DB directly"),
], hdr=("Requirement", "Version / Notes"))

h2("5.2  Local Installation")
para("Step 1 — Clone the repository:")
code("git clone https://github.com/Prasad-032/FREE-LEARN-LMS.git")
code("cd FREE-LEARN-LMS")

para("Step 2 — Create and activate a virtual environment:")
code("python -m venv .venv")
code(".venv\\Scripts\\activate          # Windows")
code("source .venv/bin/activate        # macOS / Linux")

para("Step 3 — Install dependencies:")
code("pip install -r requirements.txt")

para("Step 4 — Run the application (SQLite mode):")
code("python backend/app.py")

para("Step 5 — Open in browser:")
code("http://localhost:5000")

h2("5.3  Environment Variables")
para(
    "For production deployment, set the following environment variables in Render "
    "(or your hosting platform). Never hardcode these values in source code."
)
table2([
    ("PORT",               "Port for Flask to listen on. Default: 5000"),
    ("FLASK_ENV",          "Set to 'production' to disable debug mode and enable production settings."),
    ("TURSO_DATABASE_URL", "Turso DB connection URL in format: libsql://<db-name>.turso.io"),
    ("TURSO_AUTH_TOKEN",   "JWT auth token generated from the Turso dashboard for database access."),
], hdr=("Variable", "Description"))

h2("5.4  Deploy to Render")
for step in [
    "1.  Push the repository to GitHub.",
    "2.  Go to render.com → New → Web Service.",
    "3.  Connect your GitHub repository.",
    "4.  Set Build Command:  pip install -r requirements.txt",
    "5.  Set Start Command:  python backend/app_turso.py  (or use Procfile auto-detection).",
    "6.  Add environment variables: FLASK_ENV, TURSO_DATABASE_URL, TURSO_AUTH_TOKEN.",
    "7.  Click Deploy. Render will build and start the service automatically.",
]:
    bullet(step)
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 6. CODE EXPLANATION — CORE LOGIC
# ══════════════════════════════════════════════════════════════════════════════
h1("6.  Code Explanation — Core Logic")
divider()

h2("6.1  app.py — Application Entry Point")
para(
    "app.py is the main Flask application file. It creates the Flask app instance, "
    "enables CORS, registers all four Blueprints with their URL prefixes, and serves "
    "the frontend static files. On startup it calls create_tables() to initialise the "
    "database schema if it does not already exist. The PORT and FLASK_ENV environment "
    "variables control the port and debug mode."
)
for line in [
    "app.register_blueprint(sqlite_auth_bp,        url_prefix='/auth')",
    "app.register_blueprint(sqlite_course_bp,       url_prefix='/courses')",
    "app.register_blueprint(sqlite_certificate_bp,  url_prefix='/certificates')",
    "app.register_blueprint(admin_bp,               url_prefix='/admin')",
]:
    code(line)

h2("6.2  models.py — Database Schema")
para(
    "models.py defines the SQLite database connection helper get_db_connection() and "
    "the create_tables() function which runs CREATE TABLE IF NOT EXISTS statements for "
    "all four tables. The conn.row_factory = sqlite3.Row setting allows rows to be "
    "accessed as dictionaries, making JSON serialisation straightforward."
)

h2("6.3  turso_models.py — Turso DB Connection")
para(
    "turso_models.py handles the async Turso DB connection using libsql-client. "
    "Because libsql-client is async but Flask is synchronous, a run_async() helper "
    "wraps every coroutine in asyncio.run_until_complete(). The execute() function "
    "opens a new client connection per call, runs the SQL, and returns the result. "
    "execute_many() batches multiple statements in a single round trip for efficiency."
)

h2("6.4  sqlite_auth_routes.py — Authentication")
para(
    "Handles /auth/signup and /auth/login. On signup, generate_password_hash() applies "
    "PBKDF2-SHA256 with a random salt before storing the password. On login, "
    "check_password_hash() verifies the submitted password against the stored hash "
    "without ever decrypting it. The route returns user_id, name, and role on success."
)

h2("6.5  sqlite_course_routes.py — Course Management")
para(
    "Handles course CRUD. The update-progress endpoint contains the core progress logic: "
    "it reads the current total_lessons from the database, validates that completed_lessons "
    "does not exceed it, then calculates status automatically. If completed equals total, "
    "status becomes 'Completed'; otherwise 'In Progress'. The total_lessons field can also "
    "be updated in the same call to support adding new chapters to an existing course."
)

h2("6.6  sqlite_certificate_routes.py — Certificate Vault")
para(
    "Handles PDF certificate upload, listing, viewing, download, and deletion. "
    "secure_filename() from Werkzeug sanitises the uploaded filename to prevent "
    "directory traversal attacks. The file is renamed to a unique timestamped pattern "
    "(userID_name_YYYYMMDDHHMMSS.pdf) before saving. The download endpoint supports "
    "both inline viewing (default) and file download via the ?download=true query parameter."
)

h2("6.7  admin_routes.py — Super Admin Panel")
para(
    "All admin routes are protected by the admin_required decorator, which reads the "
    "X-User-ID header, queries the database for the user's role, and returns 401 or 403 "
    "if the role is not admin or super_admin. The /admin/stats endpoint uses SQL COUNT "
    "and SUM aggregations. The /admin/users/<id> endpoint computes per-user statistics "
    "including completion_rate = (completed_lessons / total_lessons) × 100 in Python "
    "after fetching the data."
)

h2("6.8  frontend/js/config.js — Environment Detection")
para(
    "config.js auto-detects whether the app is running locally or in production by "
    "checking window.location.hostname. If the hostname is localhost or 127.0.0.1, "
    "it points to http://127.0.0.1:5000 (local Flask). Otherwise it uses "
    "window.location.origin (same-origin on Render). This means no manual URL changes "
    "are needed when switching between development and production."
)
for line in [
    "const API_BASE_URL =",
    "  (hostname === 'localhost' || hostname === '127.0.0.1')",
    "    ? 'http://127.0.0.1:5000'",
    "    : window.location.origin;",
]:
    code(line)
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 7. API DOCUMENTATION
# ══════════════════════════════════════════════════════════════════════════════
h1("7.  API Documentation")
divider()

h2("7.1  Authentication Endpoints  —  /auth")
table2([
    ("POST /auth/signup",
     "Register a new user.\n"
     "Request: { name, email, password }\n"
     "Response 201: { message, user_id }\n"
     "Response 400: { message: 'Email already exists' }"),
    ("POST /auth/login",
     "Authenticate a user.\n"
     "Request: { email, password }\n"
     "Response 200: { message, user_id, name, role }\n"
     "Response 401: { message: 'Invalid credentials' }"),
], hdr=("Endpoint", "Details"))

h2("7.2  Course Endpoints  —  /courses")
table2([
    ("POST /courses/add",
     "Add a new course.\n"
     "Request: { user_id, title, platform, link, total_lessons }\n"
     "Response 201: { message, course_id }"),
    ("GET /courses/list/<user_id>",
     "List all courses for a user.\n"
     "Response 200: [ { id, title, platform, link, total_lessons, completed_lessons, status, created_at } ]"),
    ("POST /courses/update-progress",
     "Update lesson progress.\n"
     "Request: { course_id, completed_lessons, total_lessons (optional) }\n"
     "Response 200: { message: 'Progress updated successfully' }\n"
     "Response 400: if completed > total"),
    ("DELETE /courses/delete/<course_id>",
     "Delete a course by ID.\n"
     "Response 200: { message: 'Course deleted successfully' }\n"
     "Response 404: { message: 'Course not found' }"),
], hdr=("Endpoint", "Details"))

h2("7.3  Certificate Endpoints  —  /certificates")
table2([
    ("POST /certificates/add",
     "Upload a PDF certificate.\n"
     "Form data: user_id, name, domain, file (PDF only)\n"
     "Response 201: { message, certificate_id }"),
    ("GET /certificates/list/<user_id>",
     "List all certificates for a user.\n"
     "Response 200: [ { id, name, domain, file_path, uploaded_at } ]"),
    ("GET /certificates/download/<id>",
     "View or download a certificate.\n"
     "Query param: ?download=true for file download, omit for inline view.\n"
     "Response: PDF file stream"),
    ("DELETE /certificates/delete/<id>",
     "Delete a certificate and its file.\n"
     "Response 200: { message: 'Certificate deleted successfully' }"),
], hdr=("Endpoint", "Details"))

h2("7.4  Admin Endpoints  —  /admin")
para("All admin endpoints require the X-User-ID header with a valid admin or super_admin user ID.")
table2([
    ("POST /admin/login",
     "Admin authentication.\n"
     "Request: { email, password }\n"
     "Response 200: { success, admin_id, name, email, role }"),
    ("GET /admin/stats",
     "Platform-wide statistics.\n"
     "Response 200: { total_users, active_users, total_courses, total_chapters, total_certificates }"),
    ("GET /admin/users",
     "List all regular users with course and certificate counts.\n"
     "Response 200: { users: [ { id, name, email, courses_count, certificates_count } ] }"),
    ("GET /admin/users/<user_id>",
     "Detailed user profile with statistics.\n"
     "Response 200: { user, courses, certificates, statistics: { completion_rate, current_streak, ... } }"),
    ("GET /admin/courses",
     "All courses across all users (max 100).\n"
     "Response 200: { courses: [ { title, platform, user_name, user_email, status, ... } ] }"),
], hdr=("Endpoint", "Details"))
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 8. DATABASE DESIGN
# ══════════════════════════════════════════════════════════════════════════════
h1("8.  Database Design")
divider()

h2("8.1  Tables")

h3("users")
table2([
    ("id",         "INTEGER PRIMARY KEY AUTOINCREMENT — unique user identifier"),
    ("name",       "TEXT NOT NULL — full name of the user"),
    ("email",      "TEXT UNIQUE NOT NULL — login email address"),
    ("password",   "TEXT NOT NULL — PBKDF2-SHA256 hashed password"),
    ("role",       "TEXT DEFAULT 'user' — values: user | admin | super_admin"),
    ("created_at", "TEXT — ISO datetime string of account creation"),
], hdr=("Column", "Description"))

h3("courses")
table2([
    ("id",                "INTEGER PRIMARY KEY AUTOINCREMENT"),
    ("user_id",           "TEXT — foreign key referencing users.id"),
    ("title",             "TEXT — course name"),
    ("platform",          "TEXT — e.g. YouTube, Coursera, AWS Learn"),
    ("link",              "TEXT — URL to the course"),
    ("total_lessons",     "INTEGER — total number of lessons in the course"),
    ("completed_lessons", "INTEGER DEFAULT 0 — lessons marked as done"),
    ("status",            "TEXT — Not Started | In Progress | Completed"),
    ("created_at",        "TEXT — ISO datetime string"),
], hdr=("Column", "Description"))

h3("certificates")
table2([
    ("id",          "INTEGER PRIMARY KEY AUTOINCREMENT"),
    ("user_id",     "TEXT — foreign key referencing users.id"),
    ("name",        "TEXT NOT NULL — certificate / course name"),
    ("domain",      "TEXT NOT NULL — subject area e.g. Programming, Cloud"),
    ("file_path",   "TEXT NOT NULL — absolute server path to the PDF file"),
    ("uploaded_at", "TEXT — ISO datetime string of upload"),
], hdr=("Column", "Description"))

h3("streaks")
table2([
    ("user_id",            "INTEGER PRIMARY KEY — foreign key referencing users.id"),
    ("current_streak",     "INTEGER DEFAULT 0 — consecutive days of learning activity"),
    ("longest_streak",     "INTEGER DEFAULT 0 — all-time highest streak value"),
    ("last_activity_date", "TEXT — date of the most recent learning activity (YYYY-MM-DD)"),
], hdr=("Column", "Description"))

h2("8.2  Relationships")
for pt in [
    "users.id  →  courses.user_id  (one user, many courses)",
    "users.id  →  certificates.user_id  (one user, many certificates)",
    "users.id  →  streaks.user_id  (one user, one streak record)",
]:
    bullet(pt)
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 9. FEATURES & FUNCTIONALITY
# ══════════════════════════════════════════════════════════════════════════════
h1("9.  Features & Functionality")
divider()

features = [
    ("User Registration & Login",
     "Users register with name, email, and password. The password is hashed before storage. "
     "On login, the hash is verified and user_id, name, and role are returned. The frontend "
     "stores user_id in localStorage for subsequent API calls."),
    ("Course Management",
     "Users can add courses by providing a title, platform, URL, and total lesson count. "
     "Courses are listed per user and displayed with progress bars. Users can update "
     "completed lessons at any time, and the status transitions automatically."),
    ("Progress Tracking",
     "Progress is tracked at the lesson level. The formula completion% = (completed ÷ total) × 100 "
     "drives the progress bar. Status auto-updates: 0% = Not Started, 1–99% = In Progress, "
     "100% = Completed. Total lessons can also be updated to accommodate new chapters."),
    ("Certificate Vault",
     "Users upload PDF certificates via a multipart form. The file is sanitised, renamed with "
     "a unique timestamp, and saved to the server. Users can view certificates inline in the "
     "browser or download them. Deleting a certificate removes both the DB record and the file."),
    ("Streak Tracking",
     "Each time a user updates progress, the system compares last_activity_date with today. "
     "If consecutive, current_streak increments. If a day is missed, it resets to 0. "
     "The longest_streak value is always preserved regardless of resets."),
    ("Super Admin Dashboard",
     "Admins access a separate dashboard showing total users, active users, total courses, "
     "total lessons, and total certificates. They can drill into individual user profiles "
     "to see all courses, certificates, and a computed completion rate."),
    ("Role-Based Access Control",
     "The admin_required decorator enforces access on every admin route. It reads X-User-ID "
     "from the request header, queries the database for the role, and blocks access with "
     "HTTP 401 or 403 if the role is not admin or super_admin."),
    ("Dark Mode",
     "The login page includes a dark mode toggle that switches CSS custom properties "
     "and saves the preference to localStorage so it persists across sessions."),
]
for title, desc in features:
    h2(title)
    para(desc)

pb()

# ══════════════════════════════════════════════════════════════════════════════
# 10. ERROR HANDLING & SECURITY
# ══════════════════════════════════════════════════════════════════════════════
h1("10.  Error Handling & Security")
divider()

h2("10.1  Error Handling")
table2([
    ("400 Bad Request",    "Returned when required fields are missing or validation fails (e.g. completed > total)."),
    ("401 Unauthorized",   "Returned by admin routes when no X-User-ID header is provided."),
    ("403 Forbidden",      "Returned when the user's role is not admin or super_admin."),
    ("404 Not Found",      "Returned when a course or certificate ID does not exist in the database."),
    ("500 Internal Error", "Returned by admin routes when an unexpected exception occurs. Full traceback is printed server-side."),
    ("Frontend errors",    "Fetch API errors are caught with .catch() and displayed to the user via message elements or alerts."),
], hdr=("Error", "Handling"))

h2("10.2  Authentication Security")
for pt in [
    "Passwords are hashed with PBKDF2-SHA256 using a random salt via Werkzeug. Plain text passwords are never stored.",
    "check_password_hash() performs constant-time comparison to prevent timing attacks.",
    "Admin routes require the X-User-ID header and verify the role from the database on every request.",
    "Admin login checks role IN ('admin', 'super_admin') directly in the SQL query.",
]:
    bullet(pt)

h2("10.3  File Upload Security")
for pt in [
    "secure_filename() from Werkzeug strips path separators and dangerous characters from filenames.",
    "Only PDF MIME type is accepted — the allowed_file() function checks the file extension.",
    "Files are renamed with a unique timestamped pattern to prevent filename collisions and enumeration.",
    "Upload directory is created with os.makedirs(exist_ok=True) to ensure it always exists.",
]:
    bullet(pt)

h2("10.4  Data Protection")
for pt in [
    "Production secrets (Turso URL, auth token) are stored as environment variables, never in source code.",
    "CORS is enabled via Flask-CORS to control which origins can access the API.",
    "SQLite parameterised queries (? placeholders) prevent SQL injection throughout all routes.",
    "The .gitignore file excludes database.db, .env, credentials.json, and __pycache__ from version control.",
]:
    bullet(pt)
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 11. TESTING
# ══════════════════════════════════════════════════════════════════════════════
h1("11.  Testing")
divider()
para(
    "FreeLearn LMS was tested manually during development. No automated test suite "
    "exists at this stage. The following scenarios were verified:"
)
table2([
    ("User Registration",      "Signup with valid data → user created. Duplicate email → 400 error returned."),
    ("User Login",             "Correct credentials → user_id and role returned. Wrong password → 401 returned."),
    ("Course Add",             "All fields provided → course created with status 'Not Started'."),
    ("Progress Update",        "completed < total → status 'In Progress'. completed = total → status 'Completed'."),
    ("Progress Validation",    "completed > total → 400 error returned with descriptive message."),
    ("Certificate Upload",     "Valid PDF → file saved, DB record created. Non-PDF → 400 error returned."),
    ("Certificate Download",   "?download=true → file download. No param → inline PDF view in browser."),
    ("Certificate Delete",     "Record removed from DB and file deleted from server filesystem."),
    ("Admin Login",            "Valid admin credentials → admin_id and role returned. Invalid → 401."),
    ("Admin RBAC",             "Regular user ID in X-User-ID header → 403 Forbidden on all admin routes."),
    ("Admin Stats",            "Correct COUNT and SUM values returned matching database state."),
    ("Environment Detection",  "config.js correctly switches API_BASE_URL between localhost and Render."),
    ("Render Deployment",      "App starts via Procfile, connects to Turso DB, serves frontend correctly."),
], hdr=("Test Scenario", "Expected & Observed Result"))
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 12. LIMITATIONS
# ══════════════════════════════════════════════════════════════════════════════
h1("12.  Limitations")
divider()
for pt in [
    "Session management uses localStorage which is vulnerable to XSS attacks. JWT tokens would be more secure.",
    "No email verification on signup — any email address can be registered without confirmation.",
    "Streak tracking requires manual progress updates; there is no automated activity detection.",
    "The admin panel does not yet support disabling or banning user accounts.",
    "No automated test suite exists — all testing was done manually.",
    "Certificate files are stored on the server filesystem; on Render's free tier, the filesystem is ephemeral and files may be lost on redeploy.",
    "The libsql-client library opens a new HTTP connection per query, which adds latency compared to a persistent connection pool.",
    "No pagination on the /admin/courses endpoint — limited to 100 results.",
    "Dark mode is only implemented on the login page, not across all frontend pages.",
]:
    bullet(pt)
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 13. FUTURE IMPROVEMENTS
# ══════════════════════════════════════════════════════════════════════════════
h1("13.  Future Improvements")
divider()
table2([
    ("JWT Authentication",        "Replace localStorage sessions with signed JWT tokens for stateless, secure auth."),
    ("Email Verification",        "Send a confirmation email on signup using SendGrid or AWS SES."),
    ("Progressive Web App",       "Add service worker and manifest.json for mobile install and offline support."),
    ("AI Course Recommendations", "LLM-based engine to suggest free courses based on completed topics."),
    ("Automated Testing",         "pytest suite for all Flask routes + GitHub Actions CI pipeline."),
    ("Persistent File Storage",   "Move certificate uploads to AWS S3 or Cloudflare R2 for persistent storage."),
    ("Pagination",                "Add cursor-based pagination to all list endpoints."),
    ("User Account Management",   "Admin ability to disable, enable, and delete user accounts."),
    ("Learning Analytics Charts", "Visual bar/pie charts for weekly learning time and category distribution."),
    ("Multi-language (i18n)",     "Internationalisation support for regional learners."),
    ("Connection Pooling",        "Replace per-query Turso connections with a persistent connection pool."),
    ("Full Dark Mode",            "Extend dark mode toggle to all frontend pages, not just login."),
], hdr=("Improvement", "Description"))
pb()

# ══════════════════════════════════════════════════════════════════════════════
# 14. HOW TO USE — USER GUIDE
# ══════════════════════════════════════════════════════════════════════════════
h1("14.  How to Use — User Guide")
divider()

h2("14.1  Getting Started")
for step in [
    "1.  Open the application at http://localhost:5000 (local) or the Render URL (production).",
    "2.  Click 'Create Account' on the login page to register with your name, email, and password.",
    "3.  After registration, log in with your email and password.",
    "4.  You will be redirected to your personal dashboard.",
]:
    bullet(step)

h2("14.2  Adding a Course")
for step in [
    "1.  On the dashboard, click '+ Add Course'.",
    "2.  Enter the course title, platform (e.g. YouTube), course URL, and total number of lessons.",
    "3.  Click 'Add Course'. The course appears in your dashboard with status 'Not Started'.",
]:
    bullet(step)

h2("14.3  Tracking Progress")
for step in [
    "1.  Find the course on your dashboard.",
    "2.  Click 'Update Progress' and enter the number of lessons you have completed.",
    "3.  The progress bar and status update automatically.",
    "4.  When completed lessons equal total lessons, status changes to 'Completed'.",
]:
    bullet(step)

h2("14.4  Uploading a Certificate")
for step in [
    "1.  Go to the Certificates section on your dashboard.",
    "2.  Click 'Upload Certificate'.",
    "3.  Enter the certificate name, domain (subject area), and select a PDF file.",
    "4.  Click Upload. The certificate appears in your vault.",
    "5.  Use 'View' to open the PDF inline or 'Download' to save it locally.",
]:
    bullet(step)

h2("14.5  Admin Access")
for step in [
    "1.  On the login page, click 'Super Admin Access'.",
    "2.  Enter admin email and password.",
    "3.  You will be redirected to the admin dashboard.",
    "4.  View platform-wide stats, browse all users, and inspect individual user profiles.",
]:
    bullet(step)

# ── Save ──────────────────────────────────────────────────────────────────
doc.save("FreeLearn_LMS_Code_Documentation.docx")
print("Saved: FreeLearn_LMS_Code_Documentation.docx")
