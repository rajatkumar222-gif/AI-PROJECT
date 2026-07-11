@echo off
echo ============================================
echo   Jarvis Sci-Fi Interface - Setup and Run
echo ============================================

cd /d "%~dp0"

if not exist venv_fix (
    echo [1/3] Creating fresh environment...
    py -3.11 -m venv venv_fix

    echo [2/3] Installing dependencies...
    .\venv_fix\Scripts\python -m pip install "mediapipe==0.10.9" "protobuf==3.20.3" opencv-python pyautogui numpy
) else (
    echo [Skipping] Environment venv_fix found. starting...
)

echo [3/3] Running Jarvis...
.\venv_fix\Scripts\python main.py

pause
