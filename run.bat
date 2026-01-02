@echo off
echo Starting Airtel Sim Card App...
echo.
echo Access from PC: http://127.0.0.1:8000/
echo Access from Mobile: http://10.4.0.253:8000/
echo.
start http://10.4.0.253:8000/
python manage.py runserver 0.0.0.0:8000
pause