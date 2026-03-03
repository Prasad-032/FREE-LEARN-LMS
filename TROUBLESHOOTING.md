# 🔧 FreeLearn LMS - Troubleshooting Guide

## Firebase Authentication Issues

### Problem: "auth/unauthorized-domain" Error

**Solution:**
1. Go to [Firebase Console](https://console.firebase.google.com/project/free-learn-lms-cf940/authentication/settings)
2. Click on **Authentication** → **Settings** → **Authorized domains**
3. Add these domains:
   - `localhost`
   - `127.0.0.1`
4. Click **Add domain** for each one
5. Wait 1-2 minutes for changes to propagate

### Problem: Firebase not working at all

**Common Causes:**
1. **Opening files directly (file:// protocol)**
   - ❌ Wrong: Double-clicking `index.html`
   - ✅ Correct: Running HTTP server and accessing `http://localhost:8000/index.html`

2. **Frontend server not running**
   ```bash
   # Start the frontend server
   cd frontend
   python -m http.server 8000
   ```
   Or use the batch file:
   ```bash
   start_frontend.bat
   ```

3. **Backend server not running**
   ```bash
   # Start the backend server
   cd backend
   python app.py
   ```
   Or use the batch file:
   ```bash
   start_server.bat
   ```

### Testing Firebase

1. Start the frontend server:
   ```bash
   cd frontend
   python -m http.server 8000
   ```

2. Open the test page:
   ```
   http://localhost:8000/test-firebase.html
   ```

3. Click the buttons in order:
   - **Test Firebase Init** - Should show success
   - **Test Google Sign-In** - Should open Google popup
   - **Check Current User** - Should show your info after sign-in
   - **Sign Out** - Should sign you out

## Backend Connection Issues

### Problem: "Error connecting to server"

**Check:**
1. Backend server is running on port 5000
2. No firewall blocking port 5000
3. Correct backend URL in frontend files

**Fix:**
```bash
# Check if backend is running
curl http://127.0.0.1:5000/

# Should return: "FreeLearn LMS Backend is running with SQLite!"
```

### Problem: CORS errors

**Solution:**
The backend already has CORS enabled. If you still see CORS errors:
1. Make sure you're accessing via `http://localhost:8000` (not `file://`)
2. Check that backend is running
3. Clear browser cache and reload

## Database Issues

### Problem: "No such table" errors

**Solution:**
```bash
cd backend
# Delete old database
del database.db  # Windows
rm database.db   # Mac/Linux

# Restart backend (will recreate tables)
python app.py
```

### Problem: Courses not showing up

**Check:**
1. User is logged in (check localStorage in browser DevTools)
2. Backend is running
3. Check browser console for errors (F12)

**Debug:**
```javascript
// In browser console
console.log(localStorage.getItem('user_id'));
console.log(localStorage.getItem('user_name'));
```

## YouTube Chapter Detection Issues

### Problem: Chapters not showing

**Reasons:**
1. Video doesn't have chapters in description
2. Network request blocked
3. Video is private/unlisted

**Check:**
- Open the YouTube video
- Look for timestamps in the description (e.g., "0:00 Introduction")
- If no timestamps exist, chapters won't be detected

## Quick Start Checklist

- [ ] Python installed
- [ ] Flask installed (`pip install flask flask-cors`)
- [ ] Backend server running (`cd backend && python app.py`)
- [ ] Frontend server running (`cd frontend && python -m http.server 8000`)
- [ ] Firebase authorized domains configured (localhost, 127.0.0.1)
- [ ] Accessing via `http://localhost:8000/index.html` (not file://)
- [ ] Browser allows popups for localhost

## Port Already in Use

### Backend (Port 5000)
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:5000 | xargs kill -9
```

### Frontend (Port 8000)
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:8000 | xargs kill -9
```

## Browser Console Errors

Press **F12** to open Developer Tools and check:
1. **Console tab** - JavaScript errors
2. **Network tab** - Failed requests
3. **Application tab** → **Local Storage** - User data

## Still Having Issues?

1. Clear browser cache (Ctrl+Shift+Delete)
2. Try incognito/private mode
3. Try a different browser
4. Check firewall/antivirus settings
5. Restart both servers
6. Check the test page: `http://localhost:8000/test-firebase.html`
