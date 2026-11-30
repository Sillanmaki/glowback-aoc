@echo off
cd /d "%~dp0"
py -3 glowback.py --device 05F6:AC37 --screen AG276UZD --openrgb off --mode average --fps 30
if errorlevel 1 pause
