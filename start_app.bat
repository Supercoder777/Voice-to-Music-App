@echo off
echo.
echo 🎵 Voice to Music App 🎵
echo ========================
echo.

cd /d "%~dp0"

:: Check if virtual environment exists
if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...
    python -m venv .venv
    echo Installing packages...
    .venv\Scripts\python.exe -m pip install --upgrade pip
    .venv\Scripts\python.exe -m pip install -r requirements.txt
)

:: Run the app with clean launcher (no warnings)
echo Starting application...
echo.
.venv\Scripts\python.exe launch_app.py
