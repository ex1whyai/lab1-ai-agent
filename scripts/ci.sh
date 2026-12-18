#!/bin/sh
set -eu

python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m pytest -k BasicAddition
.venv/bin/python -m PyInstaller --noconfirm --onefile --name hello --paths src --distpath build/dist --workpath build/work --specpath build src/hello/main.py
./build/dist/hello | grep -Fx 'Hello, World!'
