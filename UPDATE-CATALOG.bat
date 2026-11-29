@echo off
cd /d "%~dp0"
where py >nul 2>&1
if %errorlevel%==0 (py -3 update_catalog.py) else (python update_catalog.py)
pause
