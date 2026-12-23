@echo off
cd /d "%~dp0"
python -m venv venv || goto fail
"venv\Scripts\python.exe" -m pip install -r requirements.txt || goto fail
"venv\Scripts\python.exe" -m playwright install chromium || goto fail
echo Installation complete.
pause
exit /b 0
:fail
echo Installation failed.
pause
exit /b 1
