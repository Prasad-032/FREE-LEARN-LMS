@echo off
echo Starting FreeLearn LMS Backend Server...
echo.
cd backend
call ..\.venv\Scripts\activate.bat
python app.py
pause
