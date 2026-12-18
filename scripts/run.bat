@echo off
setlocal

python -m venv .venv
if errorlevel 1 exit /b %errorlevel%
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
if errorlevel 1 exit /b %errorlevel%
set PYTHONPATH=src
.venv\Scripts\python.exe -m hello
exit /b %errorlevel%
