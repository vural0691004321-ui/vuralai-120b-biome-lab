@echo off
cd /d "%~dp0"
start "" http://127.0.0.1:8090
python setup_and_run_120b.py
pause
