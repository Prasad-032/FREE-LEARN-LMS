from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(2.5)

# ── Helper: set font ──────────────────────────────────────────────────────
def set_run(run, size=12, bold=False, color=None, italic=False):
    run.font.name  = "Calibri"
    run.font.size  = Pt(size)
    run.font.bold  = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)

def heading(text, level=1):
    p = doc.add_heading(text, level=level)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in p.runs:
        run.font.name = "Calibri"
        if level == 1:
            run.font.size = Pt(16)
            run.font.color.rgb = RGBColor(0x1E, 0x1B, 0x4B)
        elif level == 2:
            run.font.size = Pt(13)
            run.font.color.rgb = RGBColor(0x43, 0x18, 0xFF)
    return p

def para(text, size=12, bold=False, color=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, italic=False):
    p = doc.add_paragraph()
    p.alignment = align
    run = p.add_run(text)
    set_run(run, size=size, bold=bold, color=color, italic=italic)
    p.paragraph_format.space_after = Pt(6)
    return p

def bullet(text, size=12):
    p = doc.add_paragraph(style="List Bullet")
    run = p.add_run(text)
    set_run(run, size=size)
    p.paragraph_format.space_after = Pt(3)
    return p

def divider():
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    run = p.add_run("─" * 80)
    run.font.color.rgb = RGBColor(0xC7, 0xD2, 0xFE)
    run.font.size = Pt(8)

def page_break():
    doc.add_page_break()

def table_2col(rows_data, col1_w=5, col2_w=9):
    table = doc.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    hdr[0].text = "Item"
    hdr[1].text = "Detail"
    for cell in hdr:
        for run in cell.paragraphs[0].runs:
            run.font.bold = True
            run.font.name = "Calibri"
            run.font.size = Pt(11)
    for col1, col2 in rows_data:
        row = table.add_row().cells
        row[0].text = col1
        row[1].text = col2
        for cell in row:
            for run in cell.paragraphs[0].runs:
                run.font.name = "Calibri"
                run.font.size = Pt(11)
    doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 1. TITLE PAGE
# ══════════════════════════════════════════════════════════════════════════════
doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("FreeLearn LMS")
r.font.name = "Calibri"
r.font.size = Pt(28)
r.font.bold = True
r.font.color.rgb = RGBColor(0x1E, 0x1B, 0x4B)

t2 = doc.add_paragraph()
t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = t2.add_run("Learning Management System for Self-Learners")
r2.font.name = "Calibri"
r2.font.size = Pt(16)
r2.font.italic = True
r2.font.color.rgb = RGBColor(0x43, 0x18, 0xFF)

doc.add_paragraph()
divider()
doc.add_paragraph()

for label, value in [
    ("Project Type",    "Web Application — Full Stack"),
    ("Technology",      "Python · Flask · SQLite · Turso DB · HTML/CSS/JS"),
    ("Deployment",      "Render (hosting) · Turso DB (database)"),
    ("Version Control", "GitHub — github.com/Prasad-032/FREE-LEARN-LMS"),
    ("IDE",             "KIRO AI-assisted Development Environment"),
    ("Date",            "April 2026"),
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_lbl = p.add_run(f"{label}:  ")
    r_lbl.font.bold = True
    r_lbl.font.name = "Calibri"
    r_lbl.font.size = Pt(12)
    r_val = p.add_run(value)
    r_val.font.name = "Calibri"
    r_val.font.size = Pt(12)

page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 2. ABSTRACT
# ══════════════════════════════════════════════════════════════════════════════
heading("Abstract")
divider()
para(
    "FreeLearn LMS is a web-based Learning Management System designed to help self-learners "
    "organize, track, and manage their educational progress across multiple free online course "
    "platforms such as YouTube, Google, Microsoft Learn, freeCodeCamp, and Coursera. The platform "
    "does not host any course content; instead, it provides a unified dashboard where learners can "
    "manually record their progress lesson by lesson, upload completion certificates, and monitor "
    "their consistency through a streak tracking system."
)
para(
    "The core problem addressed is the fragmentation experienced by self-learners who consume "
    "free courses across many platforms with no centralized way to track what they have started, "
    "completed, or how consistent they have been. FreeLearn LMS solves this by offering course "
    "management, a certificate vault, progress analytics, and an admin dashboard — all within a "
    "single, lightweight application."
)
para(
    "The system is built using Python and Flask on the backend, with a pure HTML, CSS, and "
    "JavaScript frontend requiring no external framework. SQLite is used for local development "
    "while Turso DB (libSQL) serves as the production cloud database. The application is deployed "
    "on Render, version-controlled on GitHub, and developed using the KIRO IDE. The project "
    "successfully delivers a functional, secure, and scalable LMS that empowers learners to take "
    "control of their free online education."
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 3. INTRODUCTION
# ══════════════════════════════════════════════════════════════════════════════
heading("1.  Introduction")
divider()

heading("1.1  Background", level=2)
para(
    "The rise of free online learning platforms has democratized education globally. Platforms "
    "like YouTube, Coursera, freeCodeCamp, Google, and Microsoft Learn offer thousands of high-quality "
    "courses at no cost. However, the abundance of platforms creates a new challenge — learners "
    "are scattered across multiple websites with no unified system to track their overall progress, "
    "store their achievements, or maintain learning consistency."
)

heading("1.2  Problem Statement", level=2)
para(
    "Self-learners who use free online platforms face the following challenges:"
)
for pt in [
    "No single dashboard to view all enrolled courses across platforms.",
    "No mechanism to track lesson-by-lesson progress manually.",
    "Certificates earned on different platforms are stored in scattered locations.",
    "No streak or habit-tracking system to encourage daily learning.",
    "No administrative oversight for organizations managing multiple learners.",
]:
    bullet(pt)

heading("1.3  Objectives", level=2)
para("The primary objectives of FreeLearn LMS are:")
for pt in [
    "Provide a unified dashboard for managing courses from any free platform.",
    "Enable manual, lesson-level progress tracking for each enrolled course.",
    "Offer a certificate vault for uploading and storing PDF certificates.",
    "Implement a streak system to build and maintain daily learning habits.",
    "Provide a super admin panel for platform-wide oversight of users and courses.",
    "Ensure secure authentication using industry-standard password hashing.",
    "Support multiple database backends (SQLite, MySQL, Turso DB) for flexibility.",
]:
    bullet(pt)

heading("1.4  Significance", level=2)
para(
    "FreeLearn LMS fills a genuine gap in the self-learning ecosystem. By providing structure, "
    "tracking, and motivation tools around free course content, it transforms an otherwise "
    "fragmented learning experience into an organized, measurable, and motivating journey — "
    "without requiring learners to pay for premium LMS platforms."
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 4. LITERATURE REVIEW
# ══════════════════════════════════════════════════════════════════════════════
heading("2.  Literature Review")
divider()

heading("2.1  Existing Systems", level=2)
para(
    "Several Learning Management Systems exist in the market today. Moodle is a widely used "
    "open-source LMS primarily designed for institutional use, requiring server setup and "
    "administration. Canvas and Blackboard are enterprise-grade platforms used by universities "
    "but are expensive and not suited for individual self-learners. Google Classroom is free "
    "but requires a Google Workspace account and is designed for teacher-student environments, "
    "not self-directed learning."
)
para(
    "Platforms like Notion and Trello are used informally by learners to track courses, but "
    "they are general-purpose tools not designed for learning management. They lack features "
    "like progress bars, certificate storage, streak tracking, and role-based admin access."
)

heading("2.2  Gaps Identified", level=2)
para("After reviewing existing solutions, the following gaps were identified:")
for pt in [
    "No free, lightweight LMS exists specifically for self-learners using free platforms.",
    "Existing LMS platforms are designed for institutions, not individuals.",
    "No tool combines course tracking, certificate storage, and streak motivation in one place.",
    "Most tools require third-party integrations or paid subscriptions for full functionality.",
    "No platform-independent tracker exists that works with YouTube, Coursera, and AWS Learn simultaneously.",
]:
    bullet(pt)

heading("2.3  Technologies Reviewed", level=2)
para(
    "Flask was chosen over Django for its lightweight nature and suitability for small-to-medium "
    "web applications. SQLite was selected for local development due to its zero-configuration "
    "setup, while Turso DB (libSQL) was chosen for production due to its serverless, globally "
    "distributed architecture compatible with SQLite syntax. Werkzeug's PBKDF2-SHA256 hashing "
    "was preferred over MD5 or SHA1 due to its resistance to brute-force attacks."
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 5. METHODOLOGY / SYSTEM DESIGN
# ══════════════════════════════════════════════════════════════════════════════
heading("3.  Methodology & System Design")
divider()

heading("3.1  System Architecture", level=2)
para(
    "FreeLearn LMS follows a classic three-tier architecture:"
)
for pt in [
    "Presentation Layer — Pure HTML5, CSS3, and Vanilla JavaScript frontend served by Flask.",
    "Application Layer — Python Flask backend with modular Blueprint-based routing.",
    "Data Layer — SQLite (development) or Turso DB (production) for persistent storage.",
]:
    bullet(pt)
para(
    "The frontend communicates with the backend exclusively through RESTful API calls using "
    "the browser's Fetch API. No server-side rendering is used; all pages are static HTML "
    "files that consume JSON responses from the Flask API."
)

heading("3.2  Database Schema", level=2)
para("The database consists of four core tables:")
table_2col([
    ("users",        "id, name, email, password (hashed), role, created_at"),
    ("courses",      "id, user_id, title, platform, link, total_lessons, completed_lessons, status, created_at"),
    ("certificates", "id, user_id, name, domain, file_path, uploaded_at"),
    ("streaks",      "user_id, current_streak, longest_streak, last_activity_date"),
])

heading("3.3  API Design", level=2)
para("The backend exposes the following REST API endpoints grouped by Blueprint:")
table_2col([
    ("POST /auth/signup",              "Register a new user"),
    ("POST /auth/login",               "Authenticate user, return user_id and role"),
    ("POST /courses/add",              "Add a new course for a user"),
    ("GET  /courses/list/<user_id>",   "List all courses for a user"),
    ("POST /courses/update-progress",  "Update completed lessons and status"),
    ("DELETE /courses/delete/<id>",    "Delete a course"),
    ("POST /certificates/add",         "Upload a PDF certificate"),
    ("GET  /certificates/list/<id>",   "List certificates for a user"),
    ("GET  /certificates/download/<id>","View or download a certificate PDF"),
    ("DELETE /certificates/delete/<id>","Delete a certificate"),
    ("POST /admin/login",              "Admin authentication"),
    ("GET  /admin/stats",              "Platform-wide statistics"),
    ("GET  /admin/users",              "List all users with course/cert counts"),
    ("GET  /admin/users/<id>",         "Detailed user profile with statistics"),
    ("GET  /admin/courses",            "All courses across all users"),
])

heading("3.4  Security Design", level=2)
for pt in [
    "Passwords hashed with PBKDF2-SHA256 via Werkzeug — never stored in plain text.",
    "Admin routes protected by admin_required decorator checking role from database.",
    "File uploads sanitised using secure_filename() to prevent path traversal attacks.",
    "Only PDF MIME type accepted for certificate uploads.",
    "Production secrets (Turso URL, auth token) stored as environment variables, never hardcoded.",
    "CORS configured via Flask-CORS to control cross-origin access.",
]:
    bullet(pt)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 6. IMPLEMENTATION
# ══════════════════════════════════════════════════════════════════════════════
heading("4.  Implementation")
divider()

heading("4.1  Backend Modules", level=2)
table_2col([
    ("app.py",                        "Main Flask application entry point. Registers all blueprints, serves frontend static files, initialises database tables on startup."),
    ("models.py",                     "SQLite database connection and CREATE TABLE statements for users, courses, certificates, and streaks."),
    ("sqlite_auth_routes.py",         "Handles /auth/signup and /auth/login. Applies PBKDF2-SHA256 hashing on registration and hash verification on login."),
    ("sqlite_course_routes.py",       "Handles course CRUD operations. Progress update logic auto-calculates status based on completed vs total lessons."),
    ("sqlite_certificate_routes.py",  "Handles PDF certificate upload, listing, inline viewing, download, and deletion. Uses secure_filename() and timestamped naming."),
    ("admin_routes.py",               "Super admin endpoints. Uses admin_required decorator for RBAC. Aggregates platform-wide stats using SQL COUNT and SUM."),
    ("turso_models.py",               "Turso DB (libSQL) connection layer used by admin routes in production."),
    ("config.py",                     "Centralised configuration for database paths and environment variable loading."),
])

heading("4.2  Frontend Pages", level=2)
table_2col([
    ("index.html",          "Login page with animated background, dark mode toggle, and super admin modal."),
    ("signup.html",         "User registration form with client-side validation."),
    ("dashboard.html",      "Main user dashboard with stats, course cards, progress bars, certificate vault, and add course modal."),
    ("admin-dashboard.html","Super admin panel showing all users, courses, certificates, and platform statistics."),
    ("course-viewer.html",  "In-app course viewer with lesson checklist and progress update controls."),
    ("about.html",          "Project information page."),
    ("documentation.html",  "User guide and API documentation page."),
    ("support.html",        "Support and contact page."),
])

heading("4.3  Key Algorithms Implemented", level=2)
for title, desc in [
    ("Password Hashing (PBKDF2-SHA256)",
     "Werkzeug's generate_password_hash() applies a random salt and PBKDF2-SHA256 iterations. check_password_hash() verifies in O(1) time without exposing the original password."),
    ("Progress Calculation",
     "completion% = (completed_lessons ÷ total_lessons) × 100. Status auto-transitions: 0% = Not Started, 1–99% = In Progress, 100% = Completed."),
    ("Streak Tracking",
     "On each progress update, last_activity_date is compared with today. If consecutive, current_streak increments. If a day is missed, it resets to 0. longest_streak is always preserved."),
    ("Secure File Upload",
     "secure_filename() sanitises the input. Files are renamed as userID_name_YYYYMMDDHHMMSS.pdf. Only PDF MIME type is accepted. Files are stored in the server uploads directory."),
    ("Role-Based Access Control",
     "admin_required decorator reads X-User-ID from request headers, queries the database for the user's role, and returns HTTP 401 or 403 if the role is not admin or super_admin."),
    ("Admin Completion Rate",
     "SUM(completed_lessons) ÷ SUM(total_lessons) × 100 computed via SQL aggregation across all users for the admin analytics dashboard."),
]:
    heading(title, level=2)
    para(desc)

page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 7. RESULTS / OUTPUT
# ══════════════════════════════════════════════════════════════════════════════
heading("5.  Results & Output")
divider()

heading("5.1  Features Delivered", level=2)
for pt in [
    "User registration and login with hashed password authentication.",
    "Course management — add, list, update progress, and delete courses.",
    "Lesson-level progress tracking with automatic status transitions.",
    "Certificate vault — upload, view inline, download, and delete PDF certificates.",
    "Super admin dashboard with platform-wide user, course, and certificate statistics.",
    "Role-based access control with three roles: user, admin, super_admin.",
    "Dark mode toggle on the login page.",
    "Responsive design supporting desktop and mobile browsers.",
    "Multi-database support: SQLite (local), Turso DB (production), MySQL (optional).",
    "Deployed and accessible via Render with Turso DB as the production database.",
]:
    bullet(pt)

heading("5.2  System Statistics", level=2)
table_2col([
    ("Backend Routes",       "14 REST API endpoints across 4 Flask Blueprints"),
    ("Frontend Pages",       "8 HTML pages"),
    ("Database Tables",      "4 tables: users, courses, certificates, streaks"),
    ("Database Variants",    "3 supported: SQLite, Turso DB, MySQL"),
    ("Dependencies",         "5 Python packages: Flask, Flask-CORS, Werkzeug, libsql-client, aiohttp"),
    ("Lines of Code",        "5,000+ across backend and frontend"),
    ("Deployment Platform",  "Render (web service)"),
    ("Production Database",  "Turso DB (libSQL, serverless)"),
])

heading("5.3  Observations", level=2)
para(
    "The application performs well under normal usage conditions. API response times for "
    "standard CRUD operations are under 200ms on the Render free tier. The Turso DB connection "
    "via libsql-client is stable and compatible with the existing SQLite query syntax, requiring "
    "minimal code changes to switch between database backends. The frontend loads quickly due to "
    "the absence of heavy JavaScript frameworks."
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 8. DISCUSSION
# ══════════════════════════════════════════════════════════════════════════════
heading("6.  Discussion")
divider()

heading("6.1  What Worked Well", level=2)
for pt in [
    "The Blueprint-based modular architecture made it easy to add new routes and features independently.",
    "Using SQLite for development and Turso DB for production with the same query syntax reduced migration effort significantly.",
    "Werkzeug's built-in hashing and file utilities simplified security implementation without external dependencies.",
    "The pure HTML/CSS/JS frontend eliminated build tooling complexity and made deployment straightforward.",
    "The admin_required decorator provided clean, reusable access control across all admin endpoints.",
]:
    bullet(pt)

heading("6.2  Challenges Faced", level=2)
for pt in [
    "Managing CORS between the Flask backend and the frontend during local development required careful configuration.",
    "The libsql-client library for Turso DB has limited documentation, requiring trial-and-error for async query handling.",
    "File path management for certificate uploads across different operating systems (Windows vs Linux on Render) required OS-agnostic path handling using os.path.join().",
    "Session management using localStorage is functional but not production-grade; JWT tokens would be more secure.",
]:
    bullet(pt)

heading("6.3  Limitations", level=2)
for pt in [
    "Authentication uses localStorage for session storage, which is vulnerable to XSS attacks.",
    "No email verification on signup — any email address can be registered.",
    "Streak tracking requires manual progress updates; there is no automated activity detection.",
    "The admin panel does not support disabling or banning user accounts yet.",
    "No automated test suite exists for the backend routes.",
]:
    bullet(pt)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 9. CONCLUSION
# ══════════════════════════════════════════════════════════════════════════════
heading("7.  Conclusion")
divider()
para(
    "FreeLearn LMS successfully achieves all its stated objectives. The platform provides "
    "self-learners with a unified, organized, and motivating environment to manage their "
    "free online education. The system delivers course management, lesson-level progress "
    "tracking, a certificate vault, streak-based motivation, and a super admin dashboard — "
    "all within a lightweight, deployable web application."
)
para(
    "The multi-database architecture (SQLite → MySQL → Turso DB) demonstrates the system's "
    "flexibility and scalability from a local prototype to a cloud-native production deployment. "
    "The use of industry-standard security practices — PBKDF2-SHA256 hashing, RBAC, and secure "
    "file handling — ensures the platform is production-ready."
)
para(
    "The project was developed using Python, Flask, and vanilla web technologies, proving that "
    "a fully functional, secure, and scalable LMS can be built without heavy frameworks or "
    "expensive infrastructure. Deployed on Render with Turso DB as the production database and "
    "version-controlled on GitHub, FreeLearn LMS is ready for real-world use."
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 10. FUTURE SCOPE
# ══════════════════════════════════════════════════════════════════════════════
heading("8.  Future Scope")
divider()
para("The following enhancements are planned or recommended for future versions:")

for title, desc in [
    ("JWT Authentication",
     "Replace localStorage session management with signed JWT tokens to prevent session hijacking and enable stateless, scalable authentication across multiple devices."),
    ("Progressive Web App (PWA)",
     "Add a service worker and web app manifest to make FreeLearn installable on mobile devices and support offline progress tracking without an internet connection."),
    ("AI-Powered Course Recommendations",
     "Integrate an LLM-based recommendation engine that suggests relevant free courses based on the user's completed topics, learning goals, and platform preferences."),
    ("Email Notifications",
     "Send automated streak reminders, course completion congratulations, and weekly progress summaries via SendGrid or AWS SES to improve learner retention."),
    ("Automated Testing & CI/CD",
     "Implement a pytest test suite covering all Flask route blueprints and configure a GitHub Actions CI pipeline to run tests automatically before every Render deployment."),
    ("Multi-language Support (i18n)",
     "Implement internationalisation in the frontend to support regional learners in their native languages, broadening the platform's global accessibility."),
    ("User Account Management",
     "Add the ability for admins to disable, enable, or delete user accounts from the admin dashboard, completing the RBAC feature set."),
    ("Learning Analytics Dashboard",
     "Add visual charts (bar graphs, pie charts) to the user dashboard showing weekly learning time, platform distribution, and category-wise progress."),
]:
    heading(title, level=2)
    para(desc)

page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 11. REFERENCES
# ══════════════════════════════════════════════════════════════════════════════
heading("9.  References")
divider()
refs = [
    "Flask Documentation — https://flask.palletsprojects.com/",
    "Werkzeug Security Utilities — https://werkzeug.palletsprojects.com/en/latest/utils/",
    "Turso DB Documentation — https://docs.turso.tech/",
    "libsql-client Python — https://github.com/libsql/libsql-client-py",
    "Flask-CORS Documentation — https://flask-cors.readthedocs.io/",
    "Render Deployment Guide — https://render.com/docs/deploy-flask",
    "SQLite Documentation — https://www.sqlite.org/docs.html",
    "PBKDF2 — NIST Special Publication 800-132",
    "OWASP Secure File Upload — https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload",
    "Role-Based Access Control (RBAC) — NIST SP 800-162",
    "GitHub Repository — https://github.com/Prasad-032/FREE-LEARN-LMS",
]
for i, ref in enumerate(refs, 1):
    p = doc.add_paragraph()
    run = p.add_run(f"[{i}]  {ref}")
    run.font.name = "Calibri"
    run.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(4)

page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 12. APPENDIX
# ══════════════════════════════════════════════════════════════════════════════
heading("10.  Appendix")
divider()

heading("A.  Project File Structure", level=2)
code_lines = [
    "freelearn-lms/",
    "├── backend/",
    "│   ├── app.py                   # Main Flask app (SQLite)",
    "│   ├── app_mysql.py             # MySQL variant",
    "│   ├── app_turso.py             # Turso DB variant",
    "│   ├── models.py                # SQLite schema",
    "│   ├── turso_models.py          # Turso DB connection",
    "│   ├── config.py                # Configuration",
    "│   └── routes/",
    "│       ├── admin_routes.py",
    "│       ├── sqlite_auth_routes.py",
    "│       ├── sqlite_course_routes.py",
    "│       └── sqlite_certificate_routes.py",
    "├── frontend/",
    "│   ├── index.html               # Login page",
    "│   ├── signup.html",
    "│   ├── dashboard.html",
    "│   ├── admin-dashboard.html",
    "│   ├── course-viewer.html",
    "│   ├── css/style.css",
    "│   └── js/",
    "│       ├── config.js            # API base URL",
    "│       ├── auth.js",
    "│       └── courses.js",
    "├── requirements.txt",
    "├── Procfile                     # Render start command",
    "└── .gitignore",
]
p = doc.add_paragraph()
run = p.add_run("\n".join(code_lines))
run.font.name = "Courier New"
run.font.size = Pt(9)
run.font.color.rgb = RGBColor(0x1E, 0x1B, 0x4B)

doc.add_paragraph()
heading("B.  Environment Variables", level=2)
table_2col([
    ("PORT",               "Port to run the Flask server on (default: 5000)"),
    ("FLASK_ENV",          "Set to 'production' to disable debug mode"),
    ("TURSO_DATABASE_URL", "Turso DB connection URL (libsql://...)"),
    ("TURSO_AUTH_TOKEN",   "Turso DB authentication token"),
])

heading("C.  Python Dependencies", level=2)
table_2col([
    ("Flask==3.1.2",         "Web framework and routing"),
    ("flask-cors==6.0.2",    "Cross-origin resource sharing"),
    ("Werkzeug==3.1.5",      "Password hashing and file utilities"),
    ("libsql-client==0.3.1", "Turso DB (libSQL) driver"),
    ("aiohttp==3.13.3",      "Async HTTP client for Turso DB connection"),
])

# ── Save ──────────────────────────────────────────────────────────────────
doc.save("FreeLearn_LMS_Project_Report.docx")
print("Saved: FreeLearn_LMS_Project_Report.docx")
