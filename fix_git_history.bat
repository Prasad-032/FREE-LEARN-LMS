@echo off
echo ========================================
echo Git History Cleanup Script
echo ========================================
echo.
echo This script will help you clean your Git history
echo and remove the exposed Firebase API key.
echo.
echo IMPORTANT: Make sure you have:
echo 1. Regenerated your Firebase API key
echo 2. Updated frontend/js/firebase-config.js with NEW key
echo 3. Tested that your app works with the new key
echo.
pause
echo.

echo Step 1: Creating backup...
echo ========================================
if not exist "..\freelearn-lms-backup" (
    mkdir ..\freelearn-lms-backup
    xcopy /E /I /Y . ..\freelearn-lms-backup
    echo Backup created at: ..\freelearn-lms-backup
) else (
    echo Backup folder already exists. Skipping...
)
echo.
pause

echo Step 2: Removing Git history...
echo ========================================
if exist ".git" (
    rmdir /S /Q .git
    echo Git history removed
) else (
    echo No .git folder found
)
echo.
pause

echo Step 3: Initializing fresh repository...
echo ========================================
git init
git add .
git commit -m "Initial commit - secure configuration"
echo Fresh repository created
echo.
pause

echo Step 4: Instructions for GitHub...
echo ========================================
echo.
echo Now you need to:
echo.
echo 1. Go to: https://github.com/Prasad-032/FREE-LEARN-LMS
echo 2. Settings -^> Danger Zone -^> Delete this repository
echo 3. Create a new repository with the same name
echo 4. Make it PRIVATE
echo 5. Don't initialize with README
echo.
echo After creating the new repository, run these commands:
echo.
echo   git remote add origin https://github.com/Prasad-032/FREE-LEARN-LMS.git
echo   git branch -M main
echo   git push -u origin main --force
echo.
echo ========================================
echo.
pause

echo Done!
echo.
echo Your local repository is now clean.
echo Follow the instructions above to push to GitHub.
echo.
pause
