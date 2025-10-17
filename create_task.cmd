@echo off
REM Run this as Administrator to create a daily 6:00 AM task
REM The task will run: powershell -ExecutionPolicy Bypass -File "D:\PositivePrabhakar\start.ps1"

schtasks /Create /SC DAILY /TN "PositivePrabhakarStart" /TR "powershell -ExecutionPolicy Bypass -File \"D:\PositivePrabhakar\start.ps1\"" /ST 06:00 /RL HIGHEST /F
echo Task created: PositivePrabhakarStart (daily 06:00)
pause
