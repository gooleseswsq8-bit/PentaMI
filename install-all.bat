@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM ============================================
REM   PentaMI - Full Installation & Packaging
REM   Cài đặt đầy đủ + Đóng gói EXE
REM ============================================

title PentaMI - Full Setup & Package

echo.
echo ╔═══════════════════════════════════════════════╗
echo ║   PENTAMI - FULL SETUP & PACKAGING WIZARD     ║
echo ║   Cài đặt Đầy Đủ + Đóng Gói Executable      ║
echo ╚═══════════════════════════════════════════════╝
echo.

REM Kiểm tra Python
echo [1/5] Kiểm tra Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Python chưa được cài đặt hoặc không trong PATH
    echo.
    echo Bạn có muốn cài đặt Python 3.11 bây giờ? (Y/N)
    set /p install_python="Nhập lựa chọn: "
    
    if /i "!install_python!"=="Y" (
        echo Đang cài đặt Python...
        winget install Python.Python.3.11 -e --source winget 2>nul
        if errorlevel 1 (
            echo.
            echo ❌ Không thể cài đặt Python tự động
            echo Vui lòng tải từ: https://www.python.org/
            pause
            exit /b 1
        )
    ) else (
        echo ❌ Không thể tiếp tục
        pause
        exit /b 1
    )
) else (
    for /f "tokens=*" %%i in ('python --version 2^>^&1') do set python_version=%%i
    echo ✓ !python_version!
)

REM Virtual Environment
echo.
echo [2/5] Thiết lập Virtual Environment...
if exist "venv" (
    echo ✓ Virtual Environment đã tồn tại
) else (
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Lỗi tạo Virtual Environment
        pause
        exit /b 1
    )
    echo ✓ Virtual Environment tạo thành công
)

call venv\Scripts\activate.bat

REM Cài đặt Dependencies
echo.
echo [3/5] Cài đặt thư viện (2-3 phút)...
pip install --upgrade pip setuptools wheel >nul 2>&1
if exist "requirements.txt" (
    pip install -r requirements.txt
) else (
    pip install pygame fastapi uvicorn pydantic requests pyinstaller
)
echo ✓ Thư viện cài đặt thành công

REM Cài đặt PyInstaller
echo.
echo [4/5] Chuẩn bị packaging...
pip install pyinstaller >nul 2>&1
echo ✓ PyInstaller sẵn sàng

REM Packaging
echo.
echo [5/5] Đóng gói ứng dụng (2-5 phút)...
echo ⏳ Vui lòng chờ...

if exist "build" rmdir /s /q build >nul 2>&1
if exist "dist" rmdir /s /q dist >nul 2>&1

if exist "PentaMI.spec" (
    pyinstaller PentaMI.spec
) else (
    pyinstaller --onefile --windowed --icon=app.ico --add-data "config:config" --add-data "core:core" --add-data "handlers:handlers" --add-data "ui:ui" --add-data "memory:memory" main.py
)

if errorlevel 1 (
    echo.
    echo ❌ Lỗi packaging
    pause
    exit /b 1
)

echo ✓ Packaging hoàn tất

REM Hoàn tất
echo.
echo ╔═══════════════════════════════════════════════╗
echo ║      ✓ SETUP & PACKAGING HOÀN TẤT THÀNH CÔNG! ║
echo ║                                               ║
echo ║  📦 Executable: dist/PentaMI.exe              ║
echo ║  🚀 Chạy ứng dụng: run.bat                    ║
echo ║  📖 Hướng dẫn: QUICKSTART.md hoặc README.md   ║
echo ╚═══════════════════════════════════════════════╝
echo.

set /p open_dist="Bạn có muốn mở thư mục dist không? (Y/N): "
if /i "!open_dist!"=="Y" (
    start explorer.exe dist
)

pause
exit /b 0
