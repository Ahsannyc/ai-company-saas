@echo off
REM Run both backend and frontend for AI Company SaaS
REM This script opens two command windows automatically

echo.
echo ========================================
echo AI Company SaaS - Startup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if .env exists
if not exist .env (
    echo ERROR: .env file not found
    echo Please copy .env.example to .env and add your ANTHROPIC_API_KEY
    pause
    exit /b 1
)

echo Starting AI Company SaaS...
echo.
echo This will open two command windows:
echo 1. Backend API (FastAPI on port 8000)
echo 2. Frontend UI (Streamlit on port 8501)
echo.
pause

REM Start backend in a new window
echo Starting backend...
start "AI Company - Backend" cmd /k "python -m uvicorn backend.main:app --reload"

REM Give backend a moment to start
timeout /t 3 /nobreak

REM Start frontend in a new window
echo Starting frontend...
start "AI Company - Frontend" cmd /k "streamlit run frontend/app.py"

echo.
echo ========================================
echo Services starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:8501
echo ========================================
echo.
echo Press any key to close this window (services will keep running)
pause
