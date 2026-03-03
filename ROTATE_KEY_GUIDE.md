# 🔄 How to Rotate Firebase API Key

## Step-by-Step Visual Guide

---

## Step 1: Go to Google Cloud Console

1. Open: https://console.cloud.google.com/apis/credentials
2. You'll see a page titled "Credentials"

---

## Step 2: Find Your API Key

Look for a list of API keys. You should see:

```
┌─────────────────────────────────────────────────────────┐
│ API Keys                                                │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ Browser key (auto created by Firebase)                 │
│ AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao               │
│ Created: [date]                                         │
│ [Edit] [Delete]                                         │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

**Click on the key name** (the text "Browser key..." or the API key itself)

---

## Step 3: Edit the Key

You'll see a page with key details:

```
┌─────────────────────────────────────────────────────────┐
│ Edit API key                                            │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ Name: Browser key (auto created by Firebase)           │
│                                                         │
│ Key: AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao          │
│                                                         │
│ [Rotate Key] ← Click this button                       │
│                                                         │
│ Application restrictions                                │
│ ○ None                                                  │
│ ○ HTTP referrers (web sites)                           │
│ ○ IP addresses                                          │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

**Click the "Rotate Key" button**

---

## Step 4: Confirm Rotation

A dialog will appear:

```
┌─────────────────────────────────────────────────────────┐
│ Rotate API key?                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ This will generate a new API key and invalidate        │
│ the old one. Applications using the old key will        │
│ stop working.                                           │
│                                                         │
│ Are you sure you want to continue?                     │
│                                                         │
│           [Cancel]  [Rotate Key]                        │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

**Click "Rotate Key" to confirm**

---

## Step 5: Copy the New Key

After rotation, you'll see:

```
┌─────────────────────────────────────────────────────────┐
│ API key rotated successfully                            │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ New key: AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX   │
│                                                         │
│ [Copy] ← Click to copy                                  │
│                                                         │
│ Make sure to update your applications with the new key │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

**Click "Copy" or manually select and copy the new key**

**IMPORTANT:** Save this key somewhere safe! You'll need it in the next step.

---

## Step 6: Update Your Local Config

1. Open your project folder
2. Navigate to: `frontend/js/firebase-config.js`
3. Open the file in a text editor
4. Find this line:
   ```javascript
   apiKey: "AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao",
   ```
5. Replace with your NEW key:
   ```javascript
   apiKey: "AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
   ```
6. Save the file

---

## Step 7: Add Restrictions (IMPORTANT!)

Back in Google Cloud Console, on the same page:

1. Scroll down to "Application restrictions"
2. Select: **"HTTP referrers (web sites)"**
3. Click "Add an item"
4. Add these URLs one by one:
   ```
   http://localhost:8000/*
   http://127.0.0.1:8000/*
   https://localhost:8000/*
   https://127.0.0.1:8000/*
   ```
5. Click "Save" at the bottom

---

## Step 8: Test Your App

1. Start backend:
   ```bash
   cd backend
   python app.py
   ```

2. Start frontend:
   ```bash
   cd frontend
   python -m http.server 8000
   ```

3. Open browser: http://localhost:8000/signup.html

4. Click "Continue with Google"

5. Should work! ✅

---

## ✅ What You Just Did

- ✅ Rotated (regenerated) your Firebase API key
- ✅ Old key is now invalid (can't be used anymore)
- ✅ New key is active
- ✅ Updated your local config with new key
- ✅ Added restrictions to prevent abuse
- ✅ Tested that everything works

---

## 🎯 Next Steps

Now that you have a new key, you need to:

1. **Clean Git History** (so old key is removed from GitHub)
   - Read: `URGENT_ACTION_CHECKLIST.md`
   - Follow Step 2: Clean Git History

2. **Push Clean Code** (with new key in gitignored file)
   - The new key will NOT be committed to Git
   - It's in `firebase-config.js` which is gitignored

---

## ⚠️ Important Notes

### About the Old Key
- The old key (`AIzaSyBdqVGnVmRZ2xoSLXEqfi6t-Pp7uJly1Ao`) is now INVALID
- It won't work anymore
- This is good! It means the exposed key is useless now

### About the New Key
- Keep it in `frontend/js/firebase-config.js` only
- This file is gitignored (won't be committed)
- Don't share it publicly
- Don't commit it to Git

### About Restrictions
- Restrictions mean the key only works from localhost:8000
- Even if someone gets the key, they can't use it from other domains
- This protects your Firebase quota and prevents abuse

---

## 🆘 Troubleshooting

### Problem: Can't find "Rotate Key" button
**Solution:** 
- Make sure you clicked on the key name (not just viewing the list)
- You should be on the "Edit API key" page
- The button might be called "Regenerate Key" instead

### Problem: App doesn't work after rotation
**Solution:**
1. Check you copied the NEW key correctly
2. Check you updated `firebase-config.js` (not the HTML files)
3. Clear browser cache (Ctrl+Shift+R)
4. Restart both servers

### Problem: Still see old key in config
**Solution:**
- Make sure you saved the file after editing
- Check you're editing the right file: `frontend/js/firebase-config.js`
- Not: `frontend/js/firebase-config.example.js`

---

## ✅ Success Checklist

- [ ] Clicked "Rotate Key" in Google Cloud Console
- [ ] Copied the new key
- [ ] Updated `frontend/js/firebase-config.js` with new key
- [ ] Added restrictions (localhost:8000)
- [ ] Clicked "Save"
- [ ] Tested app - Google Sign-in works
- [ ] Ready for next step (clean Git history)

---

**Once all checked, proceed to clean Git history!** 🚀

**Read:** `URGENT_ACTION_CHECKLIST.md` - Step 2
