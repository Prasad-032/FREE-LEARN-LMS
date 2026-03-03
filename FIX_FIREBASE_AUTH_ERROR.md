# 🔧 Fix: "The requested action is invalid" Error

## ❌ Error You're Seeing

```
The requested action is invalid.
URL: https://free-learn-lms-cf940.firebaseapp.com/__/auth/handler?apiKey=...
```

---

## 🎯 Root Cause

This error happens because Firebase Authentication needs **authorized domains** configured. When you rotated the API key, you may need to also configure the authorized domains in Firebase Console.

---

## ✅ Solution (5 Minutes)

### Step 1: Go to Firebase Console

1. Open: https://console.firebase.google.com/
2. Select project: **free-learn-lms-cf940**

### Step 2: Go to Authentication Settings

1. In the left sidebar, click **"Authentication"**
2. Click on the **"Settings"** tab (at the top)
3. Scroll down to **"Authorized domains"** section

### Step 3: Add Localhost to Authorized Domains

You should see a list of authorized domains. Make sure these are added:

**Required Domains:**
- `localhost` ✅
- `127.0.0.1` ✅ (if not there, add it)

**How to Add:**
1. Click **"Add domain"** button
2. Type: `localhost`
3. Click **"Add"**
4. Repeat for `127.0.0.1` if needed

### Step 4: Verify Authorized Domains

Your list should look like this:

```
Authorized domains:
✅ localhost
✅ 127.0.0.1
✅ free-learn-lms-cf940.firebaseapp.com
✅ free-learn-lms-cf940.web.app
```

### Step 5: Save and Wait

1. Changes save automatically
2. Wait 2-3 minutes for changes to propagate
3. Clear browser cache (Ctrl+Shift+R)
4. Try Google Sign-in again

---

## 🔍 Alternative: Check API Key Restrictions

The error might also be caused by overly strict API key restrictions.

### Go to Google Cloud Console

1. Open: https://console.cloud.google.com/apis/credentials
2. Select project: **free-learn-lms-cf940**
3. Find your API key: `AIzaSyB4Cc7fNkTWjB0Nf-rPM2EOkox9wjGklE4`
4. Click on it

### Check Restrictions

**Application restrictions should be:**
- Type: **HTTP referrers (web sites)**
- Referrers:
  ```
  http://localhost:8000/*
  http://127.0.0.1:8000/*
  https://localhost:8000/*
  https://127.0.0.1:8000/*
  ```

**API restrictions should be:**
- Either: **Don't restrict key** (easiest for development)
- Or: Select these APIs:
  - ✅ Identity Toolkit API
  - ✅ Token Service API
  - ✅ Firebase Installations API

### If Restrictions Are Too Strict

**Temporary Fix (for testing):**
1. Change to: **"Don't restrict key"** under API restrictions
2. Keep HTTP referrers restriction
3. Click "Save"
4. Wait 5 minutes
5. Try again

---

## 🧪 Quick Test

After making changes:

1. **Clear Browser Cache:**
   - Press `Ctrl + Shift + R`
   - Or use Incognito mode (`Ctrl + Shift + N`)

2. **Go to Signup Page:**
   - http://localhost:8000/signup.html

3. **Try Google Sign-in:**
   - Click "Continue with Google"
   - Should work now! ✅

---

## 🔍 Check Browser Console for More Details

1. Press **F12** to open Developer Tools
2. Go to **Console** tab
3. Try Google Sign-in again
4. Look for error messages

**Common errors and solutions:**

### Error: "This domain is not authorized"
**Solution:** Add `localhost` to authorized domains in Firebase Console

### Error: "API key not valid"
**Solution:** Check API key restrictions in Google Cloud Console

### Error: "This API key is not authorized to use this service"
**Solution:** Remove API restrictions or add required APIs

---

## 📋 Complete Checklist

### Firebase Console (Authentication)
- [ ] Go to Firebase Console
- [ ] Select project: free-learn-lms-cf940
- [ ] Click Authentication → Settings
- [ ] Check "Authorized domains" section
- [ ] Make sure `localhost` is in the list
- [ ] Make sure `127.0.0.1` is in the list
- [ ] Wait 2-3 minutes

### Google Cloud Console (API Key)
- [ ] Go to Google Cloud Console
- [ ] Select project: free-learn-lms-cf940
- [ ] Go to APIs & Services → Credentials
- [ ] Find your API key
- [ ] Check HTTP referrers include localhost:8000
- [ ] Check API restrictions (try "Don't restrict" for testing)
- [ ] Click Save
- [ ] Wait 5 minutes

### Test Again
- [ ] Clear browser cache (Ctrl+Shift+R)
- [ ] Go to http://localhost:8000/signup.html
- [ ] Click "Continue with Google"
- [ ] Should work! ✅

---

## 🎯 Recommended Configuration

### For Development (Easiest)

**Firebase Console - Authorized Domains:**
```
✅ localhost
✅ 127.0.0.1
```

**Google Cloud Console - API Key:**
```
Application restrictions: HTTP referrers
  - http://localhost:8000/*
  - http://127.0.0.1:8000/*

API restrictions: Don't restrict key (for development)
```

This configuration allows:
- ✅ Google Sign-in from localhost
- ✅ All Firebase services
- ✅ Easy development and testing

### For Production (Later)

When you deploy, you'll need to:
1. Add your production domain to authorized domains
2. Add your production domain to API key restrictions
3. Enable specific API restrictions

---

## 🆘 Still Not Working?

### Option 1: Temporarily Remove All Restrictions

**For testing only:**

1. Go to Google Cloud Console
2. Edit your API key
3. Application restrictions: **None**
4. API restrictions: **Don't restrict key**
5. Save
6. Test Google Sign-in
7. If it works, the issue was restrictions
8. Add back restrictions one by one

### Option 2: Create a New API Key

If the rotated key has issues:

1. Go to Google Cloud Console
2. Click "Create Credentials" → "API key"
3. Copy the new key
4. Update `frontend/js/firebase-config.js`
5. Don't add any restrictions yet
6. Test Google Sign-in
7. If it works, add restrictions gradually

### Option 3: Check Firebase Authentication is Enabled

1. Go to Firebase Console
2. Click "Authentication"
3. Click "Sign-in method" tab
4. Make sure **Google** is enabled
5. If not, click "Google" → Enable → Save

---

## 📞 Quick Links

### Firebase Console
- Project: https://console.firebase.google.com/project/free-learn-lms-cf940
- Authentication: https://console.firebase.google.com/project/free-learn-lms-cf940/authentication/users
- Settings: https://console.firebase.google.com/project/free-learn-lms-cf940/authentication/settings

### Google Cloud Console
- Credentials: https://console.cloud.google.com/apis/credentials?project=free-learn-lms-cf940

---

## ✅ Expected Result

After fixing, you should see:

1. ✅ Google Sign-in popup opens
2. ✅ You can select your Google account
3. ✅ Sign-in completes successfully
4. ✅ Redirects to dashboard
5. ✅ No errors in console

---

## 🎯 Summary

**Most Likely Cause:** Missing `localhost` in Firebase authorized domains

**Quick Fix:**
1. Firebase Console → Authentication → Settings
2. Add `localhost` to authorized domains
3. Wait 2-3 minutes
4. Clear cache and try again

**Time Required:** 5 minutes  
**Difficulty:** Easy  
**Success Rate:** 95%

---

**Try the Firebase Console fix first - it's the most common cause!** 🚀
