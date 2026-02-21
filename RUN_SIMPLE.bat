@echo off
REM ASTITWA - QUICK START (Absolute Simplest Version)
REM No virtual environment - direct installation and run

echo.
echo ============================================
echo   ASTITWA - Quick Start (Direct Mode)
echo ============================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found
    echo Please download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✓ Python found
echo.

echo Installing dependencies (this takes 1-2 minutes)...
python -m pip install --upgrade pip -q
python -m pip install fastapi uvicorn motor pymongo pydantic python-multipart

if errorlevel 1 (
    echo ERROR: Installation failed
    pause
    exit /b 1
)

echo ✓ Dependencies ready
echo.

echo ============================================
echo   Starting ASTITWA Server...
echo ============================================
echo.
echo 🚀 Server starting...
echo 🌐 Open browser: http://localhost:8000
echo.
echo Press CTRL+C to stop
echo.

python app.py

pause
