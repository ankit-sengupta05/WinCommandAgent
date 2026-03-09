@echo off
IF EXIST venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
) ELSE (
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
)
python agent.py
pause