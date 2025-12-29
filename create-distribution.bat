@echo off
chcp 65001 >nul
REM ============================================
REM   PentaMI - Distribution Package Creator
REM   Tạo gói phân phối
REM ============================================

setlocal enabledelayedexpansion

title PentaMI - Create Distribution Package

echo.
echo ╔════════════════════════════════════════╗
echo ║   PENTAMI - DISTRIBUTION PACKAGE      ║
echo ║  Tạo gói phân phối sẵn để gửi         ║
echo ╚════════════════════════════════════════╝
echo.

set timestamp=%date:~6,4%%date:~3,2%%date:~0,2%_%time:~0,2%%time:~3,2%
set timestamp=%timestamp: =0%
set dist_name=PentaMI_v1.0.0_%timestamp%
set dist_path=distributions\%dist_name%

REM Kiểm tra dist folder
if not exist "dist" (
    echo ❌ Folder dist không tìm thấy
    echo Vui lòng chạy package.bat hoặc install-all.bat trước
    pause
    exit /b 1
)

echo ⏳ Đang tạo gói phân phối...

REM Tạo thư mục distribution
if not exist "distributions" mkdir distributions
mkdir "%dist_path%"

REM Copy file executable
if exist "dist\PentaMI.exe" (
    copy "dist\PentaMI.exe" "%dist_path%\PentaMI.exe"
    echo ✓ PentaMI.exe
) else if exist "dist\PentaMI" (
    xcopy "dist\PentaMI" "%dist_path%\PentaMI" /e /i /y >nul 2>&1
    echo ✓ PentaMI folder
) else (
    echo ❌ Executable không tìm thấy
    pause
    exit /b 1
)

REM Copy tài liệu
copy "README.md" "%dist_path%\README.md" >nul 2>&1
copy "QUICKSTART.md" "%dist_path%\QUICKSTART.md" >nul 2>&1
copy "LICENSE.txt" "%dist_path%\LICENSE.txt" >nul 2>&1

REM Tạo shortcut launcher
(
    echo @echo off
    echo cd /d "%%~dp0"
    echo if exist "PentaMI.exe" (
    echo     start PentaMI.exe
    echo ) else if exist "PentaMI\PentaMI.exe" (
    echo     start PentaMI\PentaMI.exe
    echo ) else (
    echo     echo ❌ PentaMI.exe not found
    echo     pause
    echo )
) > "%dist_path%\start.bat"

echo ✓ Tài liệu

REM Thông tin
echo.
echo ╔════════════════════════════════════════╗
echo ║   ✓ DISTRIBUTION PACKAGE TẠO THÀNH CÔNG║
echo ║                                        ║
echo ║   Folder: %dist_path%
echo ║                                        ║
echo ║   Nội dung:                           ║
echo ║   • PentaMI.exe                        ║
echo ║   • README.md                          ║
echo ║   • QUICKSTART.md                      ║
echo ║   • start.bat (Khởi động nhanh)       ║
echo ╚════════════════════════════════════════╝
echo.

set /p open_folder="Mở thư mục distribution? (Y/N): "
if /i "!open_folder!"=="Y" (
    start explorer.exe "%dist_path%"
)

pause
exit /b 0
