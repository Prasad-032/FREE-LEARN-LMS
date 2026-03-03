# 🎓 FreeLearn LMS - Learning Management System

A modern, distraction-free learning management system with Firebase authentication, YouTube integration, and progress tracking.

## ✨ Features

- 🔐 **Firebase Google Authentication** - Secure login with Google
- 📺 **YouTube Integration** - Automatic chapter detection and distraction-free viewing
- 📊 **Progress Tracking** - Track your learning progress and study time
- 📝 **Note Taking** - Take notes while learning
- ⏱️ **Study Timer** - Automatic time tracking
- 🎯 **Completion Popups** - Celebrate your achievements
- 🚀 **Modern UI** - Beautiful, responsive design

## 🚀 Quick Start

### Option 1: Automatic Startup (Recommended)

Double-click `START_APP.bat` - This will:
- Start the backend server (port 5000)
- Start the frontend server (port 8000)
- Open the application in your browser

### Option 2: Manual Startup

1. **Start Backend:**
   ```bash
   cd backend
   python app.py
   ```

2. **Start Frontend:**
   ```bash
   cd frontend
   python -m http.server 8000
   ```

3. **Open Browser:**
   ```
   http://localhost:8000/index.html
   ```

## 🔧 Firebase Setup (IMPORTANT!)

1. Go to [Firebase Console](https://console.firebase.google.com/project/free-learn-lms-cf940/authentication/settings)
2. Navigate to: **Authentication** → **Settings** → **Authorized domains**
3. Add these domains:
   - `localhost`
   - `127.0.0.1`
4. Save and wait 1-2 minutes

## 🧪 Testing Firebase

Open the test page to verify Firebase is working:
```
http://localhost:8000/test-firebase.html
```

## 📋 Requirements

- Python 3.7+
- Flask
- Flask-CORS

Install dependencies:
```bash
pip install flask flask-cors
```

## 🎯 Usage

1. **Sign Up/Login** - Use Google Sign-In or create an account
2. **Add Courses** - Click "Add Course" and enter course details
3. **Start Learning** - Click on a course to open the viewer
4. **Track Progress** - Mark lessons complete as you finish them
5. **Take Notes** - Use the sidebar to take notes while learning

## 🐛 Troubleshooting

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for detailed solutions.

### Quick Fixes:

**Firebase not working?**
- Access via `http://localhost:8000` (NOT `file://`)
- Add `localhost` to Firebase authorized domains
- Test at: `http://localhost:8000/test-firebase.html`

**Backend connection failed?**
- Ensure backend is running: `cd backend && python app.py`
- Check port 5000 is not in use

## 📝 License

MIT License - Feel free to use and modify!