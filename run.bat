@echo off
setlocal ENABLEDELAYEDEXPANSION

echo ========================================
echo AI Support Ticket Agent - Setup + Run
echo ========================================

cd /d "%~dp0"

if not exist venv (
    echo [1/5] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Failed to create virtual environment.
        pause
        exit /b 1
    )
) else (
    echo [1/5] Virtual environment already exists.
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate

echo [3/5] Installing dependencies...
python -m pip install --upgrade pip
if exist requirements.txt (
    pip install -r requirements.txt
)

echo [4/5] Running tests...
cd /d "%~dp0"
pytest tests
if errorlevel 1 (
    echo Tests failed.
    pause
    exit /b 1
)

echo [5/5] Running ticket agent with local AI...
start cmd /k python server.py
timeout /t 2 >nul
start http://localhost:8001/

echo.
pause
endlocal

