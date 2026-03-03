# 🚨 SECURITY QUICK FIX - DO THIS NOW!

## ⚠️ Your Firebase credentials and admin password are exposed on GitHub!

---

## 🎯 Quick Fix (5 Minutes)

### Step 1: Run Cleanup Script
```bash
python remove_sensitive_data.py
```

### Step 2: Set Strong Password
Edit `frontend/index.html` line 629:
```javascript
const SUPER_ADMIN_PASSWORD = 'YourNewStrongPassword123!@#';
```

### Step 3: Restrict Firebase API Key
1. Go to: https://console.firebase.google.com/
2. Select: `free-learn-lms-cf940`
3. Settings → General → Web app
4. Click "Restrict key"
5. Add domain: `localhost:8000`

### Step 4: Delete GitHub Repository
**Easiest solution:**
1. Go to: https://github.com/Prasad-032/FREE-LEARN-LMS
2. Settings → Danger Zone → Delete repository
3. Create new repository
4. Push cleaned code:
```bash
git remote remove origin
git remote add origin https://github.com/Prasad-032/FREE-LEARN-LMS.git
git push -u origin main --force
```

### Step 5: Commit Changes
```bash
git add .
git commit -m "security: Remove exposed credentials"
git push origin main
```

---

## 📋 What I've Done

✅ Created `frontend/js/firebase-config.example.js` (template)  
✅ Created `frontend/js/firebase-config.js` (your actual config, gitignored)  
✅ Updated `.gitignore` to exclude sensitive files  
✅ Created cleanup script `remove_sensitive_data.py`  
✅ Created security documentation  

---

## ⚠️ What YOU Need to Do

1. ❌ Run `python remove_sensitive_data.py`
2. ❌ Set strong admin password
3. ❌ Restrict Firebase API key
4. ❌ Delete and recreate GitHub repository
5. ❌ Push cleaned code

---

## 📖 Full Documentation

- `SECURITY_FIX_URGENT.md` - Detailed security fix guide
- `SECURE_REPOSITORY_GUIDE.md` - Complete security guide
- `SECURITY_QUICK_FIX.md` - This file

---

**Act now to secure your application!** 🔒
