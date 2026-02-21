@echo off
REM Enable PowerShell script execution for current user
REM Run this as Administrator if needed

echo.
echo ============================================
echo Enabling PowerShell Execution Policy
echo ============================================
echo.
echo This will enable script execution for better compatibility
echo.

powershell -NoProfile -Command "Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force"

if errorlevel 1 (
    echo.
    echo NOTE: If above failed, try running this as Administrator:
    echo Right-click Command Prompt/PowerShell, select "Run as administrator", then:
    echo Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
    echo.
    pause
    exit /b 1
)

echo.
echo ✓ Execution policy updated successfully!
echo You can now run START.bat normally
echo.
pause
