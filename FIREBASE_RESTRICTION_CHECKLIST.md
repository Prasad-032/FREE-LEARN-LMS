# ✅ Firebase API Key Restriction - Simple Checklist

## Quick Steps (5 Minutes)

### Step 1: Open Firebase Console
- [ ] Go to: https://console.firebase.google.com/
- [ ] Click on project: **free-learn-lms-cf940**

### Step 2: Go to Settings
- [ ] Click ⚙️ gear icon (top left)
- [ ] Click "Project settings"

### Step 3: Find API Key Link
- [ ] Scroll to "Your apps" section
- [ ] Look for "Config" section
- [ ] Click "Manage API keys in Google Cloud Console"

### Step 4: Edit API Key
- [ ] Find key: **AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao**
- [ ] Click the key name or edit icon

### Step 5: Add Restrictions
- [ ] Select: **"HTTP referrers (web sites)"**
- [ ] Click "Add an item"
- [ ] Add: `http://localhost:8000/*`
- [ ] Click "Add an item" again
- [ ] Add: `http://127.0.0.1:8000/*`
- [ ] Click "Add an item" again
- [ ] Add: `https://localhost:8000/*`
- [ ] Click "Add an item" again
- [ ] Add: `https://127.0.0.1:8000/*`

### Step 6: (Optional) Restrict APIs
- [ ] Select: **"Restrict key"**
- [ ] Check: ✅ Identity Toolkit API
- [ ] Check: ✅ Token Service API
- [ ] Check: ✅ Firebase Installations API

### Step 7: Save
- [ ] Click "Save" button at bottom
- [ ] Wait for confirmation

### Step 8: Test
- [ ] Start your app: `python -m http.server 8000`
- [ ] Open: http://localhost:8000/signup.html
- [ ] Try Google Sign-in
- [ ] Should work! ✅

---

## URLs to Add

Copy and paste these one by one:

```
http://localhost:8000/*
http://127.0.0.1:8000/*
https://localhost:8000/*
https://127.0.0.1:8000/*
```

---

## Direct Links

1. **Firebase Console:** https://console.firebase.google.com/
2. **Your Project:** https://console.firebase.google.com/project/free-learn-lms-cf940/settings/general
3. **Google Cloud Credentials:** https://console.cloud.google.com/apis/credentials

---

## Done! 🎉

Your Firebase API key is now restricted to localhost only.

**Read full guide:** `FIREBASE_API_KEY_RESTRICTION_GUIDE.md`
