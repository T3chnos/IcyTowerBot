@echo off
python -m pip install -r requirements.txt
python -m PyInstaller --onefile --noconsole --name IcyTowerBot icy_tower_bot.py
echo.
echo Gotowe: dist\IcyTowerBot.exe
pause
