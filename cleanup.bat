@echo off
echo Closing Python processes on port 8000...

REM Tìm và đóng các tiến trình Python đang chạy server FastAPI
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8000 ^| findstr LISTENING') do (
    taskkill /F /PID %%a
    echo Killed process with PID: %%a
)

REM Đóng tất cả cửa sổ Pygame/Python (nếu cần)
taskkill /F /IM python.exe 2>nul
taskkill /F /IM pythonw.exe 2>nul

REM Kiểm tra lại cổng 8000
timeout /t 2 /nobreak >nul
netstat -ano | findstr :8000
if errorlevel 1 (
    echo Port 8000 is now free.
) else (
    echo Warning: Port 8000 might still be in use.
)

echo Cleanup completed.
pause