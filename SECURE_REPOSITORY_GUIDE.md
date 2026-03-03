# 🔒 Secure Repository Guide

## Overview

This guide will help you remove exposed credentials from your GitHub repository and prevent future leaks.

---

## 🚨 Current Security Issues

### 1. Firebase API Keys Exposed
- **Files:** `frontend/index.html`, `frontend/signup.html`, `frontend/test-firebase.html`
- **Risk:** Medium (Firebase keys are meant to be public, but should be restricted)
- **Action:** Restrict API key in Firebase Console

### 2. Admin Password Exposed
- **Files:** Multiple documentation files and `frontend/index.html`
- **Risk:** HIGH (Anyone can login as admin)
- **Action:** Change password immediately

---

## 🛠️ Quick Fix (5 Steps)

### Step 1: Run the Cleanup Script
```bash
python remove_sensitive_data.py
```

This will:
- Remove Firebase config from HTML files
- Replace with external config import
- Update admin password to placeholder

### Step 2: Set Strong Admin Password

Edit `frontend/index.html` (around line 629):
```javascript
// OLD
const SUPER_ADMIN_PASSWORD = 'CHANGE_THIS_PASSWORD';

// NEW - Use a strong password
const SUPER_ADMIN_PASSWORD = 'YourStrongPassword123!@#';
```

### Step 3: Create Firebase Config

```bash
# Copy the example file
cp frontend/js/firebase-config.example.js frontend/js/firebase-config.js

# Edit with your actual credentials
# This file is gitignored and won't be committed
```

### Step 4: Restrict Firebase API Key

1. Go to: https://console.firebase.google.com/
2. Select project: `free-learn-lms-cf940`
3. Go to Project Settings → General
4. Under "Your apps" → Web app → Config
5. Click "Restrict key" or go to Google Cloud Console
6. Add restrictions:
   - **Application restrictions:** HTTP referrers
   - **Website restrictions:** 
     - `localhost:8000/*`
     - `127.0.0.1:8000/*`
     - Your production domain

### Step 5: Clean Git History

**Option A: Delete and Recreate Repository (Easiest)**
```bash
# 1. Delete repository on GitHub
# 2. Create new repository
# 3. Push cleaned code:

git remote remove origin
git remote add origin https://github.com/Prasad-032/FREE-LEARN-LMS.git
git push -u origin main --force
```

**Option B: Use BFG Repo-Cleaner**
```bash
# Install BFG
# Download from: https://rtyley.github.io/bfg-repo-cleaner/

# Remove sensitive data
java -jar bfg.jar --delete-files firebase-config.js
java -jar bfg.jar --replace-text passwords.txt

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive

# Force push
git push origin main --force
```

---

## 📋 Complete Checklist

### Immediate Actions (Critical)
- [ ] Run `python remove_sensitive_data.py`
- [ ] Set strong admin password in `frontend/index.html`
- [ ] Create `frontend/js/firebase-config.js` with your credentials
- [ ] Test that application still works
- [ ] Go to Firebase Console
- [ ] Restrict API key to your domains only
- [ ] Change admin password in database

### Git Cleanup (Important)
- [ ] Decide: Delete repo or clean history?
- [ ] If cleaning: Use BFG or git-filter-repo
- [ ] Force push cleaned repository
- [ ] Verify credentials are removed from history

### Code Updates (Required)
- [ ] Commit changes with cleanup script
- [ ] Push to GitHub
- [ ] Verify no credentials in new commits
- [ ] Update documentation with placeholders

### Documentation Updates (Recommended)
- [ ] Update README with security best practices
- [ ] Add setup instructions for Firebase config
- [ ] Remove actual passwords from all docs
- [ ] Add .env.example files

---

## 🔐 Security Best Practices

### 1. Never Commit These Files
```
# Add to .gitignore
*.env
*.env.local
*config.js (except .example.js)
credentials.json
secrets.json
*.key
*.pem
```

### 2. Use Environment Variables
```javascript
// Good
const apiKey = process.env.REACT_APP_FIREBASE_API_KEY;

// Bad
const apiKey = "AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao";
```

### 3. Use Config Files
```
project/
├── config.example.js  ← Commit this (template)
├── config.js          ← Don't commit (actual credentials)
└── .gitignore         ← Add config.js here
```

### 4. Restrict API Keys
- Add domain restrictions
- Add IP restrictions
- Use API key restrictions
- Rotate keys regularly

### 5. Use Secrets Management
- GitHub Secrets (for CI/CD)
- Environment variables
- Secret management services (AWS Secrets Manager, etc.)

---

## 🧪 Testing After Cleanup

### Test 1: Firebase Authentication
```bash
# Start servers
cd backend && python app.py
cd frontend && python -m http.server 8000

# Test Google Sign-in
# Open: http://localhost:8000/signup.html
# Click "Continue with Google"
# Should work normally
```

### Test 2: Admin Login
```bash
# Open: http://localhost:8000/index.html
# Click "Super Admin Access"
# Enter your NEW password
# Should login successfully
```

### Test 3: Check Git History
```bash
# Search for exposed credentials
git log --all --full-history --source -- "*firebase*"
git log -S "AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao"

# Should return nothing after cleanup
```

---

## 📁 File Structure After Cleanup

```
project/
├── frontend/
│   ├── js/
│   │   ├── firebase-config.example.js  ✅ Committed (template)
│   │   ├── firebase-config.js          ❌ Not committed (actual)
│   │   ├── auth.js
│   │   └── courses.js
│   ├── index.html                      ✅ No credentials
│   ├── signup.html                     ✅ No credentials
│   └── test-firebase.html              ✅ No credentials
├── backend/
│   ├── credentials.json                ❌ Not committed
│   └── ...
├── .gitignore                          ✅ Updated
├── .env.example                        ✅ Committed (template)
└── .env                                ❌ Not committed (actual)
```

---

## 🚀 Deployment Considerations

### For Production

1. **Use Environment Variables**
   ```bash
   export FIREBASE_API_KEY="your-key"
   export FIREBASE_AUTH_DOMAIN="your-domain"
   ```

2. **Use Build-Time Injection**
   ```javascript
   // webpack.config.js
   new webpack.DefinePlugin({
     'process.env.FIREBASE_API_KEY': JSON.stringify(process.env.FIREBASE_API_KEY)
   })
   ```

3. **Use Backend Proxy**
   - Don't expose Firebase config in frontend
   - Proxy all Firebase calls through your backend
   - Backend handles authentication

---

## 📞 Resources

### Firebase Security
- [Firebase Security Rules](https://firebase.google.com/docs/rules)
- [API Key Restrictions](https://firebase.google.com/docs/projects/api-keys)
- [Security Checklist](https://firebase.google.com/support/guides/security-checklist)

### Git Security
- [Removing Sensitive Data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [BFG Repo-Cleaner](https://rtyley.github.io/bfg-repo-cleaner/)
- [git-filter-repo](https://github.com/newren/git-filter-repo)

### Password Security
- [Password Generator](https://passwordsgenerator.net/)
- [Have I Been Pwned](https://haveibeenpwned.com/)
- [OWASP Password Guidelines](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

---

## ✅ Verification

After completing all steps, verify:

1. ✅ No credentials in `git log`
2. ✅ Firebase API key is restricted
3. ✅ Admin password is changed
4. ✅ Application still works
5. ✅ `.gitignore` is updated
6. ✅ Config files are external
7. ✅ Documentation has placeholders only

---

## 🎯 Summary

**What to do RIGHT NOW:**

1. Run: `python remove_sensitive_data.py`
2. Set strong admin password
3. Create `firebase-config.js` from example
4. Restrict Firebase API key
5. Clean Git history (delete repo or use BFG)
6. Test everything works
7. Push cleaned code

**Time required:** 15-30 minutes

**Difficulty:** Medium

**Impact:** HIGH - Secures your application

---

**Don't delay - secure your repository now!** 🔒
