@echo off
cd /d "%~dp0"
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [TextBoost] Python not found. Please install Python 3.8+ (64-bit).
    pause
    exit /b 1
)
start "" python main.py
