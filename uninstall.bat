@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM ============================================
REM   PentaMI - Uninstall/Cleanup Script
REM   Dọn dẹp thư mục và dữ liệu
REM ============================================

title PentaMI - Cleanup

echo.
echo ╔════════════════════════════════════════╗
echo ║    PENTAMI - CLEANUP & UNINSTALL       ║
echo ║     Dọn dẹp Ứng dụng và Dữ liệu        ║
echo ╚════════════════════════════════════════╝
echo.

REM Lưu ý
echo ⚠️  CẢNH BÁO:
echo Quá trình này sẽ xóa:
echo   • Virtual Environment (venv)
echo   • Build folders (build, dist)
echo   • Python cache files (__pycache__)
echo   • Startup shortcut (nếu có)
echo.
echo Dữ liệu ứng dụng KHÔNG bị xóa (memory/ folder)
echo.

set /p confirm="Bạn chắc chắn muốn tiếp tục? (Y/N): "
if /i not "!confirm!"=="Y" (
    echo Đã hủy
    pause
    exit /b 1
)

echo.
echo ⏳ Đang dọn dẹp...

REM Xóa Virtual Environment
if exist "venv" (
    echo   • Xóa Virtual Environment...
    rmdir /s /q venv >nul 2>&1
)

REM Xóa build folders
if exist "build" (
    echo   • Xóa build folder...
    rmdir /s /q build >nul 2>&1
)

if exist "dist" (
    echo   • Xóa dist folder...
    rmdir /s /q dist >nul 2>&1
)

REM Xóa __pycache__
echo   • Xóa Python cache...
for /d /r . %%d in (__pycache__) do (
    if exist "%%d" rmdir /s /q "%%d" >nul 2>&1
)

REM Xóa .pyc files
for /r . %%f in (*.pyc) do (
    if exist "%%f" del "%%f" >nul 2>&1
)

REM Xóa Startup shortcut
set startup_folder=%appdata%\Microsoft\Windows\Start Menu\Programs\Startup
if exist "!startup_folder!\PentaMI.bat" (
    echo   • Xóa Startup shortcut...
    del "!startup_folder!\PentaMI.bat"
)

echo.
echo ✓ Dọn dẹp hoàn tất!
echo.
echo Để cài đặt lại, hãy chạy setup.bat
echo.
pause
exit /b 0
