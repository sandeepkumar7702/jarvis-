@echo off
title JARVIS Setup
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
if errorlevel 1 (
 echo Setup failed. Python 3.11 or 3.12 is recommended.
 pause
 exit /b 1
)
echo Setup complete. Double-click start.bat.
pause
