# FreeLearn LMS

A Learning Management System built with Flask (Python) + SQLite, with a pure HTML/CSS/JS frontend.

## Project Structure

```
freelearn-lms/
├── backend/
│   ├── app.py                  # Main Flask app (SQLite)
│   ├── app_mysql.py            # MySQL variant
│   ├── models.py               # SQLite models & table creation
│   ├── mysql_models.py         # MySQL models
│   ├── config.py
│   └── routes/
│       ├── admin_routes.py
│       ├── sqlite_auth_routes.py
│       ├── sqlite_course_routes.py
│       ├── sqlite_certificate_routes.py
│       ├── mysql_auth_routes.py
│       ├── mysql_course_routes.py
│       └── mysql_certificate_routes.py
├── frontend/
│   ├── index.html              # Login page
│   ├── signup.html
│   ├── dashboard.html
│   ├── admin-dashboard.html
│   ├── course-viewer.html
│   ├── about.html
│   ├── documentation.html
│   ├── support.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── config.js           # API base URL config
│       ├── auth.js
│       └── courses.js
├── requirements.txt
├── Procfile
└── .gitignore
```

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run with SQLite (default)
python backend/app.py

# Open browser at http://localhost:5000
```

## Deploy to Render

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Set these:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python backend/app.py`
   - **Environment:** Python 3
5. Add environment variable: `FLASK_ENV=production`
6. Deploy

## Deploy to Railway

1. Push to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Railway auto-detects the `Procfile`
4. Add env var: `FLASK_ENV=production`
5. Deploy

## Environment Variables

| Variable | Description | Default |
|---|---|---|
| `PORT` | Port to run on | `5000` |
| `FLASK_ENV` | `production` disables debug mode | `development` |
| `TURSO_DATABASE_URL` | Your Turso DB URL (`libsql://...`) | hardcoded fallback |
| `TURSO_AUTH_TOKEN` | Your Turso auth token | hardcoded fallback |

> For production, always set `TURSO_DATABASE_URL` and `TURSO_AUTH_TOKEN` as environment variables in your hosting platform — never rely on the hardcoded fallback.

## Tech Stack

- **Backend:** Python, Flask, SQLite (default) / MySQL (optional)
- **Frontend:** HTML, CSS, JavaScript (no framework)
- **Auth:** Werkzeug password hashing
