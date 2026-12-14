@echo off
REM AI Legal Auditor - Windows Startup Script

echo ========================================
echo   AI LEGAL AUDITOR - STARTUP
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Check if .env file exists
if not exist ".env" (
    echo [Warning] .env file not found
    echo Creating .env from .env.example...
    if exist ".env.example" (
        copy .env.example .env
        echo [OK] Created .env file
        echo Please edit .env and add your OPENAI_API_KEY
        pause
        exit /b 1
    )
)

echo [OK] .env file found
echo.

REM Install dependencies if not already installed
echo Checking dependencies...
pip install -r requirements.txt >nul 2>&1

if errorlevel 1 (
    echo [Error] Failed to install dependencies
    echo Running pip install again with output...
    pip install -r requirements.txt
    pause
    exit /b 1
)

echo [OK] Dependencies installed
echo.

REM Create required directories
if not exist "uploads" mkdir uploads
if not exist "outputs" mkdir outputs

echo [OK] Directories created
echo.

REM Run startup check
echo Running startup checks...
python startup_check.py
echo.

REM Ask if user wants to start the server
set /p start="Start the Flask server now? (y/n): "
if /i "%start%"=="y" (
    echo.
    echo Starting Flask server...
    echo.
    echo Open your browser to: http://localhost:5000
    echo Press Ctrl+C to stop the server
    echo.
    cd backend
    python app.py
) else (
    echo.
    echo To start the server manually:
    echo   cd backend
    echo   python app.py
    echo.
    echo Then open: http://localhost:5000 in your browser
)

pause
