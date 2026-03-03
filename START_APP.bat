@echo off
echo ========================================
echo   FreeLearn LMS - Startup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Check if Flask is installed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Flask is not installed
    echo Installing Flask and dependencies...
    pip install flask flask-cors
    echo.
)

echo ========================================
echo   Starting Backend Server (Port 5000)
echo ========================================
echo.

REM Start backend in a new window
start "FreeLearn Backend" cmd /k "cd backend && python app.py"

REM Wait a bit for backend to start
timeout /t 3 /nobreak >nul

echo ========================================
echo   Starting Frontend Server (Port 8000)
echo ========================================
echo.

REM Start frontend in a new window
start "FreeLearn Frontend" cmd /k "cd frontend && python -m http.server 8000"

REM Wait a bit for frontend to start
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo   FreeLearn LMS is Starting!
echo ========================================
echo.
echo Backend:  http://127.0.0.1:5000
echo Frontend: http://localhost:8000
echo.
echo Opening application in browser...
echo.

REM Wait a bit more to ensure servers are ready
timeout /t 3 /nobreak >nul

REM Open the application in default browser
start http://localhost:8000/index.html

echo.
echo ========================================
echo   Application Started Successfully!
echo ========================================
echo.
echo IMPORTANT:
echo - Backend running in separate window
echo - Frontend running in separate window
echo - Close those windows to stop the servers
echo.
echo If you see Firebase errors:
echo 1. Make sure you're accessing via http://localhost:8000
echo 2. Add 'localhost' to Firebase authorized domains
echo 3. Check TROUBLESHOOTING.md for more help
echo.
echo Test Firebase: http://localhost:8000/test-firebase.html
echo.
pause
