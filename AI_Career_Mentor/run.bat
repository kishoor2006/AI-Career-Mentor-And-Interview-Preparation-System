@echo off
title AI Career Mentor - Web Server Launcher
echo ===================================================
echo           AI CAREER MENTOR WEB APPLICATION
echo ===================================================
echo Installing required dependencies...
pip install -r requirements.txt
echo.
echo Initializing Database...
python init_db.py
echo.
echo Starting AI Career Mentor Server...
echo Open your web browser at: http://127.0.0.1:5000
echo ===================================================
python app.py
pause
