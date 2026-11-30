@echo off
cd /d "%~dp0"
py -3 glowback.py --list --device 05F6:AC37 --screen AG276UZD --openrgb off
pause
