@echo off
echo Stopping the hidden BillIt Server...
taskkill /F /IM python.exe /T 2>nul
if %errorlevel% neq 0 (
    echo The server was already stopped!
) else (
    echo BillIt Server successfully stopped.
)
pause
