@echo off
rem Double-click to start the Stock Metadata Generator and open it in your browser.
cd /d "%~dp0"
python serve.py
if errorlevel 1 pause
