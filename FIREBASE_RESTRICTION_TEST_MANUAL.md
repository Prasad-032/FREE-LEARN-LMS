# 🧪 Firebase Restriction Testing - Manual Guide

## Overview

This guide will help you manually test if your Firebase API key restrictions are working.

---

## 🎯 What We're Testing

1. **Test 1:** Access from `localhost:8000` → Should WORK ✅
2. **Test 2:** Access from `localhost:9000` → Should FAIL ❌

If Test 1 works and Test 2 fails, your restrictions are working correctly!

---

## 📋 Prerequisites

Make sure you have:
- ✅ Completed Firebase restriction checklist
- ✅ Backend server ready to start
- ✅ Frontend files ready

---

## 🧪 Test 1: Allowed Port (Should Work)

### Step 1: Start Backend Server

Open Terminal 1:
```bash
cd backend
python app.py
```

**Expected output:**
```
Initializing SQLite database...
Tables created successfully
Starting Flask server...
 * Running on http://127.0.0.1:5000
```

Leave this terminal running.

### Step 2: Start Frontend on Port 8000

Open Terminal 2:
```bash
cd frontend
python -m http.server 8000
```

**Expected output:**
```
Serving HTTP on :: port 8000 (http://[::]:8000/) ...
```

Leave this terminal running.

### Step 3: Test Google Sign-in

1. Open browser: **http://localhost:8000/signup.html**
2. You should see the signup page
3. Click **"Continue with Google"** button
4. Google Sign-in popup should appear
5. Try to sign in with your Google account

**✅ Expected Result:**
- Google Sign-in popup opens
- You can select your Google account
- Sign-in completes successfully
- You're redirected to dashboard

**If it works:** ✅ Test 1 PASSED

**If it fails:** ❌ Something is wrong with your Firebase config

---

## 🧪 Test 2: Restricted Port (Should Fail)

### Step 1: Keep Backend Running

Keep Terminal 1 running (backend on port 5000)

### Step 2: Start Frontend on Port 9000

Open Terminal 3 (NEW terminal):
```bash
cd frontend
python -m http.server 9000
```

**Expected output:**
```
Serving HTTP on :: port 9000 (http://[::]:9000/) ...
```

### Step 3: Test Google Sign-in

1. Open browser: **http://localhost:9000/signup.html**
2. You should see the signup page
3. Click **"Continue with Google"** button
4. Try to sign in with your Google account

**❌ Expected Result:**
- Google Sign-in popup may open
- You should see an error message like:
  - "This API key is not authorized to use this service or API"
  - "API key not valid. Please pass a valid API key."
  - "This domain is not authorized to use this API key"
- Sign-in should NOT complete

**If it fails with error:** ✅ Test 2 PASSED (restrictions working!)

**If it works:** ❌ Restrictions are not active yet

---

## 📊 Interpreting Results

### Scenario 1: Both Tests Pass ✅✅
```
Test 1 (port 8000): ✅ Works
Test 2 (port 9000): ❌ Fails with error
```

**Result:** 🎉 **SUCCESS!** Your restrictions are working perfectly!

**What this means:**
- Your API key only works from localhost:8000
- Unauthorized ports/domains cannot use your Firebase
- Your application is secure

**Next steps:**
- You're done! ✅
- Stop the server on port 9000 (not needed)
- Continue development on port 8000

---

### Scenario 2: Test 1 Passes, Test 2 Also Passes ✅✅
```
Test 1 (port 8000): ✅ Works
Test 2 (port 9000): ✅ Also works (should fail!)
```

**Result:** ⚠️ **RESTRICTIONS NOT ACTIVE**

**Possible reasons:**
1. Restrictions take 5-10 minutes to propagate
2. You didn't save changes in Google Cloud Console
3. You accidentally added port 9000 to allowed list
4. Browser cache is causing issues

**What to do:**
1. Wait 10 minutes and test again
2. Go back to Google Cloud Console
3. Verify restrictions are saved
4. Check that only these URLs are allowed:
   - `http://localhost:8000/*`
   - `http://127.0.0.1:8000/*`
   - `https://localhost:8000/*`
   - `https://127.0.0.1:8000/*`
5. Clear browser cache (Ctrl+Shift+R)
6. Test again

---

### Scenario 3: Both Tests Fail ❌❌
```
Test 1 (port 8000): ❌ Fails
Test 2 (port 9000): ❌ Fails
```

**Result:** ❌ **SOMETHING IS WRONG**

**Possible reasons:**
1. Firebase configuration is incorrect
2. Restrictions are too strict
3. Backend server is not running
4. Firebase project has issues

**What to do:**
1. Check browser console (F12) for errors
2. Verify `frontend/js/firebase-config.js` exists and has correct config
3. Make sure backend server is running
4. Try temporarily removing ALL restrictions to test
5. Check Firebase Console for project status

---

### Scenario 4: Test 1 Fails, Test 2 Passes ❌✅
```
Test 1 (port 8000): ❌ Fails
Test 2 (port 9000): ✅ Works
```

**Result:** ❌ **WRONG RESTRICTIONS**

**Possible reasons:**
1. You added wrong URLs to restrictions
2. You added port 9000 instead of 8000
3. Typo in the URL

**What to do:**
1. Go back to Google Cloud Console
2. Check the allowed URLs
3. Make sure you have: `http://localhost:8000/*`
4. NOT: `http://localhost:9000/*`
5. Save and wait 10 minutes
6. Test again

---

## 🔍 Checking Browser Console

To see detailed error messages:

1. Open browser
2. Press **F12** (or right-click → Inspect)
3. Go to **Console** tab
4. Try Google Sign-in
5. Look for error messages

**Common error messages:**

### If Restrictions Are Working:
```
Error: This API key is not authorized to use this service or API
```
or
```
Error: API key not valid. Please pass a valid API key.
```

### If Firebase Config Is Wrong:
```
Error: Firebase: Error (auth/invalid-api-key)
```

### If Backend Is Not Running:
```
Failed to fetch
```

---

## 🧹 Cleanup After Testing

### Stop Port 9000 Server
1. Go to Terminal 3 (port 9000)
2. Press **Ctrl+C**
3. Close the terminal

### Keep These Running
- ✅ Terminal 1: Backend (port 5000)
- ✅ Terminal 2: Frontend (port 8000)

---

## 📝 Test Results Checklist

Fill this out after testing:

### Test 1 - Port 8000 (Allowed)
- [ ] Backend server started successfully
- [ ] Frontend server started on port 8000
- [ ] Signup page loaded
- [ ] Clicked "Continue with Google"
- [ ] Google Sign-in popup appeared
- [ ] Sign-in completed successfully
- [ ] Redirected to dashboard

**Result:** ✅ Pass / ❌ Fail

### Test 2 - Port 9000 (Restricted)
- [ ] Frontend server started on port 9000
- [ ] Signup page loaded
- [ ] Clicked "Continue with Google"
- [ ] Got error message about API key
- [ ] Sign-in did NOT complete

**Result:** ✅ Pass / ❌ Fail

### Overall
- [ ] Test 1 passed (port 8000 works)
- [ ] Test 2 passed (port 9000 fails)
- [ ] Restrictions are working correctly

---

## 🚀 Quick Test Commands

Copy and paste these:

### Terminal 1 - Backend
```bash
cd backend
python app.py
```

### Terminal 2 - Frontend (Port 8000)
```bash
cd frontend
python -m http.server 8000
```

### Terminal 3 - Frontend (Port 9000)
```bash
cd frontend
python -m http.server 9000
```

### Browser URLs
```
Test 1: http://localhost:8000/signup.html
Test 2: http://localhost:9000/signup.html
```

---

## 📞 Need Help?

### If Tests Are Failing
1. Read the "Interpreting Results" section above
2. Check browser console for errors (F12)
3. Verify Firebase restrictions in Google Cloud Console
4. Wait 10 minutes for restrictions to propagate
5. Read: `FIREBASE_API_KEY_RESTRICTION_GUIDE.md`

### If You're Stuck
1. Try removing restrictions temporarily
2. Test if Firebase works without restrictions
3. Then add restrictions back
4. Test again

---

## ✅ Success Criteria

Your restrictions are working correctly when:

1. ✅ Port 8000: Google Sign-in works
2. ❌ Port 9000: Google Sign-in fails with error
3. ✅ Error message mentions API key authorization
4. ✅ No errors in browser console for port 8000

---

**Good luck with testing!** 🧪
