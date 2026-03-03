# 🔐 Firebase API Key Restriction - Step-by-Step Guide

## Overview

This guide will show you exactly how to restrict your Firebase API key to prevent unauthorized use.

---

## 🎯 What We're Doing

We're adding restrictions so that your Firebase API key can ONLY be used from:
- `localhost:8000` (your local development)
- `127.0.0.1:8000` (alternative localhost)
- Your production domain (when you deploy)

---

## 📋 Step-by-Step Instructions

### Step 1: Go to Firebase Console

1. Open your browser
2. Go to: **https://console.firebase.google.com/**
3. You should see your projects list

### Step 2: Select Your Project

1. Click on your project: **free-learn-lms-cf940**
2. You'll be taken to the project dashboard

### Step 3: Go to Project Settings

1. Click the **⚙️ gear icon** (Settings) in the top left, next to "Project Overview"
2. Click **"Project settings"** from the dropdown menu

### Step 4: Find Your Web App

1. Scroll down to the **"Your apps"** section
2. You should see a **Web app** (</> icon) with your app name
3. Look for the **"Config"** section - you'll see your Firebase configuration

### Step 5: Go to Google Cloud Console

**Option A: Direct Link from Firebase**
1. In the Firebase config section, look for a link that says **"Manage API keys in Google Cloud Console"**
2. Click that link

**Option B: Manual Navigation**
1. Go to: **https://console.cloud.google.com/**
2. Select your project: **free-learn-lms-cf940**
3. In the left sidebar, click **"APIs & Services"**
4. Click **"Credentials"**

### Step 6: Find Your API Key

1. You'll see a list of API keys
2. Look for the key that matches your Firebase API key: **AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao**
3. It might be named something like:
   - "Browser key (auto created by Firebase)"
   - "Web API key"
   - Or just "API key"

### Step 7: Edit the API Key

1. Click on the **API key name** (or the pencil/edit icon)
2. You'll see the "Edit API key" page

### Step 8: Add Application Restrictions

1. Find the section: **"Application restrictions"**
2. Select: **"HTTP referrers (web sites)"**
3. Click **"Add an item"** under "Website restrictions"

### Step 9: Add Your Domains

Add these referrers one by one:

```
http://localhost:8000/*
http://127.0.0.1:8000/*
https://localhost:8000/*
https://127.0.0.1:8000/*
```

**How to add:**
1. Click **"Add an item"**
2. Paste one URL (e.g., `http://localhost:8000/*`)
3. Click **"Done"**
4. Repeat for each URL

**Important:** The `/*` at the end means "all pages on this domain"

### Step 10: (Optional) Add API Restrictions

1. Scroll down to **"API restrictions"**
2. Select: **"Restrict key"**
3. Check these APIs:
   - ✅ Identity Toolkit API
   - ✅ Token Service API
   - ✅ Firebase Installations API
   - ✅ Cloud Firestore API (if using Firestore)
   - ✅ Firebase Realtime Database API (if using Realtime Database)

This ensures the key can ONLY be used for Firebase services.

### Step 11: Save Changes

1. Scroll to the bottom
2. Click **"Save"** button
3. Wait for confirmation message

### Step 12: Verify Restrictions

1. Go back to the Credentials page
2. Your API key should now show:
   - **Application restrictions:** HTTP referrers
   - **API restrictions:** Restricted (if you added them)

---

## ✅ What This Does

### Before Restrictions
- ❌ Anyone can use your API key from any website
- ❌ Potential for abuse and quota exhaustion
- ❌ Unauthorized access to your Firebase project

### After Restrictions
- ✅ API key only works from localhost:8000
- ✅ API key only works from your specified domains
- ✅ Requests from other domains will be rejected
- ✅ Your Firebase project is protected

---

## 🧪 Testing After Restriction

### Test 1: Local Development (Should Work)
```bash
# Start your servers
cd backend && python app.py
cd frontend && python -m http.server 8000

# Open browser
http://localhost:8000/signup.html

# Try Google Sign-in
# Should work normally ✅
```

### Test 2: From Different Port (Should Fail)
```bash
# Start on different port
cd frontend && python -m http.server 9000

# Open browser
http://localhost:9000/signup.html

# Try Google Sign-in
# Should show error: "This API key is not authorized" ❌
```

This confirms your restrictions are working!

---

## 🚀 When You Deploy to Production

When you deploy your app to a real domain, you need to add it:

### Example: Deploying to Netlify/Vercel

1. Go back to Google Cloud Console → Credentials
2. Edit your API key
3. Add your production domain:
   ```
   https://yourdomain.com/*
   https://www.yourdomain.com/*
   ```
4. Save

### Example: Deploying to GitHub Pages

Add:
```
https://prasad-032.github.io/*
```

---

## 🔍 Troubleshooting

### Error: "This API key is not authorized to use this service or API"

**Cause:** Your domain is not in the allowed list

**Solution:**
1. Check the URL in your browser
2. Make sure it matches exactly what you added
3. Remember to include `/*` at the end
4. Check for http vs https

### Error: "API key not valid"

**Cause:** Wrong API key or key was deleted

**Solution:**
1. Check your `firebase-config.js` file
2. Make sure the API key matches the one in Firebase Console
3. If you created a new key, update your config file

### Restrictions Not Working

**Cause:** Changes take a few minutes to propagate

**Solution:**
1. Wait 5-10 minutes
2. Clear browser cache
3. Try again

---

## 📸 Visual Guide (What You'll See)

### Firebase Console
```
┌─────────────────────────────────────────────────────────┐
│ Firebase Console                                        │
├─────────────────────────────────────────────────────────┤
│ ⚙️ Project settings                                     │
│                                                         │
│ Your apps                                               │
│ ┌─────────────────────────────────────────────────┐   │
│ │ </> Web app                                     │   │
│ │                                                 │   │
│ │ Config                                          │   │
│ │ const firebaseConfig = {                        │   │
│ │   apiKey: "AIzaSy..."                          │   │
│ │   ...                                           │   │
│ │ }                                               │   │
│ │                                                 │   │
│ │ [Manage API keys in Google Cloud Console] ←─── │   │
│ └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

### Google Cloud Console - Credentials
```
┌─────────────────────────────────────────────────────────┐
│ APIs & Services > Credentials                           │
├─────────────────────────────────────────────────────────┤
│ API Keys                                                │
│ ┌─────────────────────────────────────────────────┐   │
│ │ Browser key (auto created by Firebase)         │   │
│ │ AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao       │   │
│ │ [Edit] ←─── Click here                         │   │
│ └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

### Edit API Key Page
```
┌─────────────────────────────────────────────────────────┐
│ Edit API key                                            │
├─────────────────────────────────────────────────────────┤
│ Name: Browser key (auto created by Firebase)           │
│                                                         │
│ Application restrictions                                │
│ ○ None                                                  │
│ ● HTTP referrers (web sites) ←─── Select this          │
│ ○ IP addresses                                          │
│ ○ Android apps                                          │
│ ○ iOS apps                                              │
│                                                         │
│ Website restrictions                                    │
│ ┌─────────────────────────────────────────────────┐   │
│ │ http://localhost:8000/*                         │   │
│ │ http://127.0.0.1:8000/*                         │   │
│ │ [+ Add an item]                                 │   │
│ └─────────────────────────────────────────────────┘   │
│                                                         │
│ API restrictions                                        │
│ ○ Don't restrict key                                    │
│ ● Restrict key ←─── Select this (optional)             │
│ ┌─────────────────────────────────────────────────┐   │
│ │ ☑ Identity Toolkit API                          │   │
│ │ ☑ Token Service API                             │   │
│ │ ☑ Firebase Installations API                    │   │
│ └─────────────────────────────────────────────────┘   │
│                                                         │
│ [Save] ←─── Click to save                              │
└─────────────────────────────────────────────────────────┘
```

---

## 📝 Quick Reference

### URLs to Add for Local Development
```
http://localhost:8000/*
http://127.0.0.1:8000/*
https://localhost:8000/*
https://127.0.0.1:8000/*
```

### APIs to Restrict To (Optional but Recommended)
```
✅ Identity Toolkit API
✅ Token Service API  
✅ Firebase Installations API
✅ Cloud Firestore API
✅ Firebase Realtime Database API
```

---

## ⚠️ Important Notes

### 1. Firebase API Keys Are Different
- Firebase API keys are meant to be public (they're in client-side code)
- Restrictions prevent abuse, not exposure
- Real security comes from Firebase Security Rules

### 2. Don't Confuse With Server Keys
- This is for web/client-side API keys
- Server keys (for backend) are different and should NEVER be exposed

### 3. Changes Take Time
- Restrictions may take 5-10 minutes to take effect
- Be patient after saving

### 4. Multiple Environments
- Add all your domains (dev, staging, production)
- Don't forget to add new domains when deploying

---

## 🎯 Summary

**What you did:**
1. ✅ Went to Firebase Console
2. ✅ Found your project settings
3. ✅ Navigated to Google Cloud Console
4. ✅ Found your API key
5. ✅ Added HTTP referrer restrictions
6. ✅ Added localhost:8000 to allowed domains
7. ✅ (Optional) Restricted to specific APIs
8. ✅ Saved changes

**Result:**
- Your API key now only works from localhost:8000
- Unauthorized domains cannot use your Firebase project
- Your application is more secure

---

## 📞 Need Help?

### Firebase Documentation
- [API Key Restrictions](https://firebase.google.com/docs/projects/api-keys)
- [Security Best Practices](https://firebase.google.com/support/guides/security-checklist)

### Google Cloud Documentation
- [API Key Best Practices](https://cloud.google.com/docs/authentication/api-keys)
- [Restricting API Keys](https://cloud.google.com/docs/authentication/api-keys#api_key_restrictions)

### Common Issues
- [Troubleshooting API Keys](https://firebase.google.com/docs/projects/api-keys#troubleshooting)

---

**Your Firebase API key is now restricted and more secure!** 🔒
