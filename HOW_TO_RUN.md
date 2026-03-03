# 🚀 How to Run FreeLearn LMS

## Step-by-Step Guide

### Step 1: Install Python (if not installed)
Download from: https://www.python.org/downloads/
Make sure to check "Add Python to PATH" during installation

### Step 2: Install Dependencies
Open Command Prompt and run:
```bash
pip install flask flask-cors
```

### Step 3: Configure Firebase (CRITICAL!)

⚠️ **This is the most important step for Firebase authentication to work!**

1. Open your browser and go to:
   https://console.firebase.google.com/project/free-learn-lms-cf940/authentication/settings

2. Click on **"Authorized domains"** section

3. Click **"Add domain"** button

4. Add these two domains (one at a time):
   - `localhost`
   - `127.0.0.1`

5. Click **Save**

6. Wait 1-2 minutes for changes to take effect

### Step 4: Start the Application

**Option A: Automatic (Easiest)**
1. Double-click `START_APP.bat`
2. Wait for both servers to start
3. Browser will open automatically

**Option B: Manual**
1. Open Command Prompt #1:
   ```bash
   cd backend
   python app.py
   ```

2. Open Command Prompt #2:
   ```bash
   cd frontend
   python -m http.server 8000
   ```

3. Open browser and go to:
   ```
   http://localhost:8000/index.html
   ```

### Step 5: Test Firebase (Optional but Recommended)

Before using the app, test Firebase:
1. Go to: `http://localhost:8000/test-firebase.html`
2. Click "Test Firebase Init" - should show ✅
3. Click "Test Google Sign-In" - should open Google popup
4. Sign in with your Google account
5. If successful, you're ready to use the app!

## 🎯 Using the Application

1. **Login/Signup**
   - Click "Continue with Google" button
   - Or use email/password (if you created an account)

2. **Add Your First Course**
   - Click "Add Course" button
   - Fill in:
     - Course Title (e.g., "Python Tutorial")
     - Platform (e.g., "YouTube")
     - Course Link (YouTube URL)
     - Total Lessons (number)
   - Click "Add Course"

3. **Start Learning**
   - Click on a course card
   - Video will load (or show fallback if can't embed)
   - Use the sidebar for chapters and notes
   - Timer tracks your study time automatically

4. **Track Progress**
   - Click "Mark Complete" when you finish a lesson
   - Progress updates automatically
   - Completion popup shows when video ends (YouTube)

## ❌ Common Errors and Solutions

### Error: "auth/unauthorized-domain"
**Solution:** Add `localhost` to Firebase authorized domains (see Step 3)

### Error: "Error connecting to server"
**Solution:** Make sure backend is running on port 5000
```bash
cd backend
python app.py
```

### Error: Firebase not loading
**Solution:** 
- Make sure you're accessing via `http://localhost:8000`
- NOT by double-clicking the HTML file (file:// won't work)
- Start frontend server: `cd frontend && python -m http.server 8000`

### Error: "Port already in use"
**Solution:**
```bash
# Windows - Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F

# Or use a different port
python app.py --port 5001
```

### Courses not showing up
**Solution:**
1. Open browser DevTools (F12)
2. Go to Console tab
3. Check for errors
4. Verify you're logged in:
   ```javascript
   console.log(localStorage.getItem('user_id'));
   ```

## 🔍 Checking if Everything is Running

### Backend Check:
Open browser and go to: `http://127.0.0.1:5000/`
Should see: "FreeLearn LMS Backend is running with SQLite!"

### Frontend Check:
Open browser and go to: `http://localhost:8000/`
Should see a directory listing or the login page

### Firebase Check:
Go to: `http://localhost:8000/test-firebase.html`
Click buttons to test each feature

## 📞 Need More Help?

1. Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for detailed solutions
2. Check browser console (F12) for error messages
3. Make sure both servers are running
4. Try the Firebase test page
5. Clear browser cache and try again

## 🎉 Success Checklist

- [ ] Python installed
- [ ] Flask installed (`pip install flask flask-cors`)
- [ ] Firebase authorized domains configured (localhost, 127.0.0.1)
- [ ] Backend running (port 5000)
- [ ] Frontend running (port 8000)
- [ ] Accessing via http://localhost:8000 (not file://)
- [ ] Can sign in with Google
- [ ] Can add courses
- [ ] Can view courses

If all checkboxes are checked, you're ready to learn! 🚀
