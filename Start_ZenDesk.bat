@echo off
title ZenDesk Server
echo Starting ZenDesk Productivity Hub...

:: Navigate to the directory where the code is
cd /d C:\pythonproject

:: Activate the virtual environment
call venv\Scripts\activate

:: Start the Streamlit application
streamlit run app.py
