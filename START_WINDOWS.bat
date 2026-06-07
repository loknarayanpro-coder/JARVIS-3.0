@echo off
title J.A.R.V.I.S. Setup
color 0B
echo.
echo  =====================================================
echo    J.A.R.V.I.S. - STARK INDUSTRIES AI ASSISTANT
echo  =====================================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python not found!
    echo  Download from: https://python.org/downloads
    echo  Make sure to check "Add Python to PATH" during install
    pause
    exit
)

echo  [OK] Python found
echo  [..] Installing dependencies...
pip install -r requirements.txt --quiet

echo  [OK] Dependencies installed
echo  [..] Starting J.A.R.V.I.S. backend...
echo.
echo  Open your browser to: http://localhost:5000
echo  Browser will open automatically in 2 seconds...
echo.
python app.py
pause
