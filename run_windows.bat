@echo off
cd /d "%~dp0"
echo ==========================================
echo             MediPedia Launcher
echo ==========================================
where py >nul 2>nul
if errorlevel 1 (
  echo Python launcher was not found. Install Python from python.org and enable PATH.
  pause
  exit /b 1
)
if not exist ".venv" (
  echo Creating virtual environment...
  py -m venv .venv
)
echo Installing required packages...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  echo Package installation failed. Check your internet connection and try again.
  pause
  exit /b 1
)
echo Starting MediPedia...
".venv\Scripts\python.exe" app.py
pause
