@echo off
setlocal

python -m venv .venv
if errorlevel 1 exit /b %errorlevel%
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
if errorlevel 1 exit /b %errorlevel%
.venv\Scripts\python.exe -m pytest -k BasicAddition
if errorlevel 1 exit /b %errorlevel%
.venv\Scripts\python.exe -m PyInstaller --noconfirm --onefile --name hello --paths src --distpath build/dist --workpath build/work --specpath build src/hello/main.py
if errorlevel 1 exit /b %errorlevel%
for /f "usebackq delims=" %%O in (`build\dist\hello.exe`) do set "OUTPUT=%%O"
if not "%OUTPUT%"=="Hello, World!" exit /b 1
exit /b 0
