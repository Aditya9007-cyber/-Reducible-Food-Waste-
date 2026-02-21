@echo off
REM ASTITWA - Robust Starter
REM Uses venv if present, otherwise falls back to system Python

pushd %~dp0
cls
echo.
echo ============================================
echo   ASTITWA Food Waste Platform
echo   Starting Now...
echo ============================================
echo.

set "VENV_PY=%~dp0venv\Scripts\python.exe"
if exist "%VENV_PY%" (
    set "PY=%VENV_PY%"
) else (
    set "PY=python"
)

%PY% --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python not found! Please install Python 3.8+ and add to PATH
    pause
    popd
    exit /b 1
)

echo Using Python: %PY%
echo Installing required packages (may take 1-2 minutes)...
%PY% -m pip install --upgrade pip
%PY% -m pip install -r requirements.txt

echo.
echo ============================================
echo   Server Starting...
echo ============================================
echo.
echo Opening http://127.0.0.1:8000 in your browser...
echo To stop: Press CTRL+C in this window

start http://127.0.0.1:8000

REM Start using uvicorn module (more robust)
%PY% -m uvicorn app:app --host 127.0.0.1 --port 8000

echo Server stopped.
pause
popd
