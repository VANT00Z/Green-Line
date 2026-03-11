@echo off
echo Activate virtual env
powershell -Command "& { c:\Users\user\Documents\GitHub\Green-Line\.venv\Scripts\Activate.ps1; python manage.py }"
echo Start manage file
start "manage.py"
