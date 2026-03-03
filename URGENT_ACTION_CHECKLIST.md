# 🚨 URGENT ACTION CHECKLIST

## You received security alerts! Follow these steps NOW:

---

## ✅ Step 1: Regenerate Firebase API Key (15 min)

### 1.1 Go to Google Cloud Console
- [ ] Open: https://console.cloud.google.com/apis/credentials
- [ ] Select project: `free-learn-lms-cf940`

### 1.2 Find and Rotate Key
- [ ] Find key: `AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao`
- [ ] Click on the key name
- [ ] Click **"Rotate Key"** button (or "Regenerate Key")
- [ ] Copy the NEW key (save it somewhere safe)

### 1.3 Update Your Local Config
- [ ] Open: `frontend/js/firebase-config.js`
- [ ] Replace old key with NEW key
- [ ] Save the file

### 1.4 Add Restrictions
- [ ] In Google Cloud Console, edit the NEW key
- [ ] Application restrictions: Select "HTTP referrers"
- [ ] Add: `http://localhost:8000/*`
- [ ] Add: `http://127.0.0.1:8000/*`
- [ ] Click **"Save"**

### 1.5 Test Your App
- [ ] Start backend: `cd backend && python app.py`
- [ ] Start frontend: `cd frontend && python -m http.server 8000`
- [ ] Open: http://localhost:8000/signup.html
- [ ] Try Google Sign-in
- [ ] Should work! ✅

---

## ✅ Step 2: Clean Git History (10 min)

### Option A: Delete & Recreate (EASIEST - RECOMMENDED)

#### 2.1 Backup Your Code
- [ ] Run: `fix_git_history.bat`
- [ ] Or manually: `mkdir ..\freelearn-lms-backup`
- [ ] Copy all files to backup folder

#### 2.2 Delete GitHub Repository
- [ ] Go to: https://github.com/Prasad-032/FREE-LEARN-LMS
- [ ] Click: Settings
- [ ] Scroll to: Danger Zone
- [ ] Click: Delete this repository
- [ ] Type repository name to confirm
- [ ] Click: I understand, delete this repository

#### 2.3 Clean Local Git
- [ ] Delete `.git` folder in your project
- [ ] Run: `git init`
- [ ] Run: `git add .`
- [ ] Run: `git commit -m "Initial commit - secure configuration"`

#### 2.4 Create New GitHub Repository
- [ ] Go to: https://github.com/new
- [ ] Repository name: `FREE-LEARN-LMS`
- [ ] Make it: **PRIVATE** ⚠️ IMPORTANT
- [ ] Don't check: Initialize with README
- [ ] Click: Create repository

#### 2.5 Push Clean Code
```bash
git remote add origin https://github.com/Prasad-032/FREE-LEARN-LMS.git
git branch -M main
git push -u origin main --force
```

---

## ✅ Step 3: Verify Everything (5 min)

### 3.1 Check Git History
- [ ] Run: `git log --all -S "AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao"`
- [ ] Should show: nothing (empty)

### 3.2 Check GitHub
- [ ] Go to your repository on GitHub
- [ ] Browse files
- [ ] Check `frontend/index.html`
- [ ] Should NOT see the old API key

### 3.3 Test Application
- [ ] App works with new key
- [ ] Google Sign-in works
- [ ] No errors in console

### 3.4 Close Alerts
- [ ] Go to: https://github.com/Prasad-032/FREE-LEARN-LMS/settings/security_analysis
- [ ] Close the secret scanning alert
- [ ] Go to Google Cloud Console
- [ ] Acknowledge the security notification

---

## ✅ Step 4: Prevent Future Issues (5 min)

### 4.1 Enable GitHub Protection
- [ ] Go to: Repository Settings → Security
- [ ] Enable: Secret scanning
- [ ] Enable: Push protection

### 4.2 Verify .gitignore
- [ ] Check `.gitignore` includes:
  - `frontend/js/firebase-config.js`
  - `credentials.json`
  - `.env`
  - `*.db`

### 4.3 Double Check
- [ ] Run: `git status`
- [ ] Make sure `firebase-config.js` is NOT listed
- [ ] If it is, it's not properly gitignored

---

## 📊 Progress Tracker

Mark your progress:

- [ ] Step 1: Regenerated Firebase API key
- [ ] Step 2: Cleaned Git history
- [ ] Step 3: Verified everything
- [ ] Step 4: Enabled protections

**When all checked:** ✅ You're secure!

---

## ⏱️ Time Estimate

- Step 1: 15 minutes
- Step 2: 10 minutes
- Step 3: 5 minutes
- Step 4: 5 minutes

**Total: 35 minutes**

---

## 🆘 If You Get Stuck

### Problem: Can't regenerate key
**Solution:** Use Firebase Console instead of Google Cloud Console

### Problem: App doesn't work after changing key
**Solution:** 
1. Check you updated `firebase-config.js` with NEW key
2. Clear browser cache (Ctrl+Shift+R)
3. Check restrictions include localhost:8000

### Problem: Git commands fail
**Solution:** 
1. Make sure you're in the project directory
2. Use the batch file: `fix_git_history.bat`
3. Follow the on-screen instructions

### Problem: Still getting alerts
**Solution:**
1. Make sure you deleted the OLD repository
2. Make sure you created a NEW repository
3. Make sure you pushed CLEAN code
4. Wait 24 hours for alerts to clear

---

## 📞 Quick Reference

### Google Cloud Console
https://console.cloud.google.com/apis/credentials

### Your GitHub Repository
https://github.com/Prasad-032/FREE-LEARN-LMS

### Firebase Console
https://console.firebase.google.com/project/free-learn-lms-cf940

---

## ✅ Success Criteria

You'll know you're done when:

1. ✅ New Firebase API key is working
2. ✅ Old key is deleted/regenerated
3. ✅ Git history is clean (no old key)
4. ✅ GitHub repository is clean
5. ✅ No more alert emails
6. ✅ App works normally

---

**Start with Step 1 NOW!** ⏰

**Read full guide:** `URGENT_GIT_HISTORY_CLEANUP.md`
