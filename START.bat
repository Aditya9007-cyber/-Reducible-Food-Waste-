@echo off
REM ASTITWA - Food Waste Platform Quick Start (Windows)
REM Fixed version that works with restricted PowerShell execution policy

echo.
echo ============================================
echo   ASTITWA - Food Waste Redistribution
echo   Hackathon MVP Setup v2
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

echo ✓ Python detected
echo.

REM Check if venv already exists
if exist "venv" (
    echo ✓ Virtual environment already exists
) else (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✓ Virtual environment created
)

echo.
echo Installing/Updating dependencies...
REM Use venv python directly instead of activating
venv\Scripts\python.exe -m pip install --upgrade pip >nul 2>&1
venv\Scripts\pip.exe install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Trying with global Python instead...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Installation failed
        pause
        exit /b 1
    )
)

echo ✓ Dependencies installed
echo.
echo ============================================
echo   ASTITWA Server Starting...
echo ============================================
echo.
echo 🚀 Server running at http://localhost:8000
echo 🌐 Open your browser and go to http://localhost:8000
echo.
echo Press CTRL+C to stop the server
echo.
echo.

REM Run with venv python
venv\Scripts\python.exe app.py

if errorlevel 1 (
    echo.
    echo ERROR: App failed to start
    echo Trying with global Python...
    python app.py
)

pause
