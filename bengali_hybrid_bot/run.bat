@echo off
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)
py src\main.py
pause
