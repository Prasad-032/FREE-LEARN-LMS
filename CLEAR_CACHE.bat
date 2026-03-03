@echo off
echo ========================================
echo   FreeLearn LMS - Cache Clear Utility
echo ========================================
echo.
echo This will help clear browser cache for the application.
echo.
echo OPTION 1: Open in Incognito/Private Mode (Recommended)
echo ---------------------------------------------------------
echo Press Ctrl+Shift+N (Chrome/Edge) or Ctrl+Shift+P (Firefox)
echo Then navigate to: http://localhost:8000/index.html
echo.
echo OPTION 2: Hard Refresh Current Page
echo ---------------------------------------------------------
echo On the login page, press: Ctrl + Shift + R
echo Or press: Ctrl + F5
echo.
echo OPTION 3: Clear Browser Cache Manually
echo ---------------------------------------------------------
echo 1. Press Ctrl + Shift + Delete
echo 2. Select "Cached images and files"
echo 3. Select "All time"
echo 4. Click "Clear data"
echo 5. Refresh the page
echo.
echo OPTION 4: Open with Cache-Busting URL
echo ---------------------------------------------------------
echo Opening cache clearing page...
echo.

REM Open the cache clearing page
start http://localhost:8000/clear-cache.html

echo.
echo ✅ Cache clearing page opened!
echo Click "Go to Login Page" to see the updated application.
echo.
echo If you still don't see the Super Admin link:
echo 1. Press Ctrl+Shift+R on the login page
echo 2. Or try Option 1 (Incognito Mode)
echo.
pause
