@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM ============================================
REM   PentaMI - Run Script
REM   Chạy ứng dụng PentaMI
REM ============================================

title PentaMI

REM Lấy đường dẫn thư mục hiện tại
set SCRIPT_DIR=%~dp0
set SCRIPT_DIR=%SCRIPT_DIR:~0,-1%

REM Kiểm tra Virtual Environment
if not exist "%SCRIPT_DIR%\venv\Scripts\activate.bat" (
    echo.
    echo ╔════════════════════════════════════════╗
    echo ║        ❌ LỖI: SETUP CHƯA HOÀN TẤT     ║
    echo ║                                        ║
    echo ║  Virtual Environment không tìm thấy   ║
    echo ║  Vui lòng chạy setup.bat trước        ║
    echo ╚════════════════════════════════════════╝
    echo.
    pause
    exit /b 1
)

REM Kích hoạt Virtual Environment
call "%SCRIPT_DIR%\venv\Scripts\activate.bat"

REM Kiểm tra main.py
if not exist "%SCRIPT_DIR%\main.py" (
    echo.
    echo ❌ Lỗi: main.py không tìm thấy
    pause
    exit /b 1
)

REM Set môi trường biến
set PYTHONPATH=%SCRIPT_DIR%
set PENTAMI_BASE_DIR=%SCRIPT_DIR%

echo.
echo ╔════════════════════════════════════════╗
echo ║          🚀 PENTAMI KHỞI ĐỘNG           ║
echo ╚════════════════════════════════════════╝
echo.

REM Hỏi về Windows Startup
echo Bạn có muốn khởi động PentaMI cùng Windows không?
echo.
echo   [1] Có - Khởi động tự động khi Windows chạy
echo   [2] Không - Chỉ chạy một lần
echo.
set /p startup_choice="Nhập lựa chọn của bạn (1 hoặc 2): "

if /i "!startup_choice!"=="1" (
    echo.
    echo ⏳ Đang thiết lập Startup Windows...
    
    REM Tạo shortcut trong Startup folder
    set startup_folder=%appdata%\Microsoft\Windows\Start Menu\Programs\Startup
    set shortcut_path=!startup_folder!\PentaMI.bat
    
    if exist "!shortcut_path!" (
        echo ✓ Startup đã tồn tại
    ) else (
        REM Tạo file batch để chạy từ startup
        (
            echo @echo off
            echo cd /d "%SCRIPT_DIR%"
            echo call venv\Scripts\activate.bat
            echo set PYTHONPATH=%SCRIPT_DIR%
            echo set PENTAMI_BASE_DIR=%SCRIPT_DIR%
            echo start "" python main.py
        ) > "!shortcut_path!"
        echo ✓ Startup đã được thiết lập thành công
    )
    echo.
) else (
    echo ✓ Startup bị hủy - Chỉ chạy một lần
)

REM Chạy ứng dụng chính
echo.
echo Đang khởi động PentaMI...
echo.

python "%SCRIPT_DIR%\main.py"

if errorlevel 1 (
    echo.
    echo ❌ Lỗi khi chạy PentaMI
    echo.
    echo Thông tin chi tiết:
    python "%SCRIPT_DIR%\main.py" 2>&1
)

pause
exit /b 0
