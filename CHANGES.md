# FreeLearn LMS — Changes & Deployment Guide

All new changes made to the project and step-by-step instructions to deploy them on Render + Turso DB.

---

## What Changed

### 1. Activity Log Feature (Learning Activity + Time Spent)

**What it does:**
Records every meaningful learning action with the time spent. Instead of just tracking progress numbers, the system now records human-readable entries like "Studied Python Basics for 25 minutes" or "Completed 2 lessons in AWS Cloud Practitioner (40 mins)".

**New files added:**
- `backend/routes/sqlite_activity_routes.py` — SQLite variant (local dev)
- `backend/routes/turso_activity_routes.py` — Turso DB variant (production)

**Files modified:**
- `backend/models.py` — added `activity_log` table
- `backend/turso_models.py` — added `activity_log` table for Turso
- `backend/app.py` — registered `/activity` blueprint (SQLite)
- `backend/app_turso.py` — registered `/activity` blueprint (Turso)
- `backend/routes/sqlite_course_routes.py` — auto-logs activity on every progress update
- `frontend/dashboard.html` — added Activity Timeline section on home tab

**New API endpoints:**
```
POST /activity/log          — log a study session or progress update
GET  /activity/feed/<user_id>  — get grouped activity feed (last 50 entries)
GET  /activity/today/<user_id> — get today's total minutes and entry count
```

---

### 2. Session Tracking in Course Viewer

**What it does:**
When a user leaves the course viewer (back button, tab close, browser close), the system silently saves how long they studied. Timer pauses when the user switches tabs and resumes when they come back.

**Files modified:**
- `frontend/course-viewer.html`
  - `goBack()` now calls `endSessionAndNavigate()` which saves session before navigating
  - `beforeunload` uses `navigator.sendBeacon` for reliable save on tab/browser close
  - `visibilitychange` pauses timer on tab switch, resumes on return
  - Sessions under 10 seconds are discarded (prevents noise from accidental opens)

---

### 3. Leave LMS Confirmation Popup

**What it does:**
When a user presses the browser back button while inside the dashboard, a popup appears asking "Leaving FreeLearn LMS?". If they confirm, they are logged out and redirected to the login page. If they stay, nothing happens.

**Files modified:**
- `frontend/dashboard.html` — added modal HTML, CSS animation, and `popstate` event handler using `history.pushState`

---

### 4. Continue Learning — Completed Courses Excluded

**What it does:**
The "Continue Learning" card on the dashboard home tab no longer shows completed courses. It now shows the first "In Progress" course, or the first "Not Started" course if nothing is in progress. If all courses are completed, it shows a congratulations state with an "Add New Course" button.

**Files modified:**
- `frontend/dashboard.html` — updated `displayCourses()` function logic

---

### 5. Landing Page (New)

**What it does:**
A new public-facing landing page built from scratch following a problem-first approach. Includes a background video hero, problem section, product mockup, feature explanations, how it works steps, stats, why FreeLearn section, benefits by audience, tech stack, and CTA.

**New files added:**
- `frontend/landing.html`

---

### 6. About Page for Landing (New)

**What it does:**
A separate About page for the public landing site. Completely independent from the in-app `about.html` which links back to the dashboard.

**New files added:**
- `frontend/about-landing.html`

---

### 7. Sitemap Page (New)

**What it does:**
A human-readable sitemap page listing all pages, their URLs, access levels (Public / Login required / Admin only), and API endpoints.

**New files added:**
- `frontend/sitemap-page.html`

---

### 8. SEO Meta Tags

**What it does:**
Added `<meta>` description, keywords, Open Graph, Twitter Card, canonical links, and `robots` directives to public pages.

**Files modified:**
- `frontend/index.html`
- `frontend/dashboard.html`
- `frontend/about.html`
- `frontend/robots.txt` (new)
- `frontend/sitemap.xml` (new)

---

### 9. Horizontal Overflow Fix

**What it does:**
Fixed the page shifting left/right when dragged with the mouse. Applied `overflow-x: hidden` and `max-width: 100vw` to both `html` and `body`.

**Files modified:**
- `frontend/dashboard.html`
- `frontend/landing.html`

---

## How to Deploy on Render + Turso

### Step 1 — Create the activity_log table in Turso DB

The new `activity_log` table must be created in your Turso database before deploying. Run this once from your local machine:

```bash
python backend/seed_turso_tables.py
```

Or run it manually via the Turso CLI:

```bash
turso db shell <your-db-name>
```

Then paste:

```sql
CREATE TABLE IF NOT EXISTS activity_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    course_id INTEGER,
    course_title TEXT,
    action_type TEXT NOT NULL,
    duration_seconds INTEGER DEFAULT 0,
    description TEXT,
    timestamp TEXT
);
```

---

### Step 2 — Verify Procfile points to Turso app

Make sure your `Procfile` contains:

```
web: python backend/app_turso.py
```

If it currently says `app.py` (SQLite mode), change it back to `app_turso.py`.

---

### Step 3 — Push to GitHub

```bash
git add .
git commit -m "feat: activity log, session tracking, leave popup, landing page, SEO fixes"
git push origin main
```

---

### Step 4 — Render auto-deploys

Render watches your GitHub `main` branch. Once you push, it will:
1. Pull the latest code
2. Run `pip install -r requirements.txt`
3. Start `python backend/app_turso.py`

You can monitor the deploy in the Render dashboard under **Deploys**.

---

### Step 5 — Verify the activity_log table exists

After deploy, test by logging in, updating a course's progress, then checking:

```
GET https://your-app.onrender.com/activity/feed/<your_user_id>
```

You should see a JSON response with your activity entries.

---

### Step 6 — Set environment variables on Render (if not already set)

Go to Render → Your Service → Environment and confirm these are set:

| Variable | Value |
|---|---|
| `FLASK_ENV` | `production` |
| `TURSO_DATABASE_URL` | `libsql://your-db.turso.io` |
| `TURSO_AUTH_TOKEN` | your Turso auth token |

---

### Rollback to SQLite (temporary)

If you need to test locally or temporarily disable Turso:

1. Change `Procfile` to:
   ```
   web: python backend/app.py
   ```
2. Push to GitHub
3. Render will redeploy using SQLite

> Note: SQLite on Render uses an ephemeral filesystem. Data resets on every redeploy. Use only for testing.

---

## Summary of New API Endpoints

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| POST | `/activity/log` | User | Log a study session or progress update |
| GET | `/activity/feed/<user_id>` | User | Get activity feed grouped by date |
| GET | `/activity/today/<user_id>` | User | Get today's total minutes |

---

## Files Added / Modified Summary

| File | Status | Description |
|---|---|---|
| `backend/routes/sqlite_activity_routes.py` | New | Activity log API — SQLite |
| `backend/routes/turso_activity_routes.py` | New | Activity log API — Turso |
| `backend/models.py` | Modified | Added activity_log table |
| `backend/turso_models.py` | Modified | Added activity_log table |
| `backend/app.py` | Modified | Registered activity blueprint |
| `backend/app_turso.py` | Modified | Registered activity blueprint |
| `backend/routes/sqlite_course_routes.py` | Modified | Auto-logs on progress update |
| `frontend/dashboard.html` | Modified | Activity timeline, leave popup, continue learning fix, overflow fix |
| `frontend/course-viewer.html` | Modified | Session save on back/close, tab pause/resume |
| `frontend/landing.html` | New | Public landing page |
| `frontend/about-landing.html` | New | Public about page |
| `frontend/sitemap-page.html` | New | Human-readable sitemap |
| `frontend/robots.txt` | New | Search engine crawl rules |
| `frontend/sitemap.xml` | New | XML sitemap for Google |
| `frontend/index.html` | Modified | SEO meta tags |
| `frontend/about.html` | Modified | SEO meta tags |
| `Procfile` | Modified | Points to app_turso.py for production |
