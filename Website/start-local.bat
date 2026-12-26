@echo off
rem Opens the website on this computer, to try it before it goes online. Close this window to stop.
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "start-local.ps1"
pause
