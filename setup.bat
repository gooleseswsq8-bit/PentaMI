@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM ============================================
REM   PentaMI - Setup Script
REM   Cài đặt Python, Dependencies và môi trường
REM ============================================

title PentaMI - Setup

echo.
echo ╔════════════════════════════════════════╗
echo ║     PENTAMI - SETUP INSTALLATION       ║
echo ║    Cài đặt Môi Trường và Thư Viện      ║
echo ╚════════════════════════════════════════╝
echo.

REM Kiểm tra Python đã cài đặt chưa
echo [1/4] Kiểm tra Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Python chưa được cài đặt hoặc không trong PATH
    echo.
    echo Bạn có muốn cài đặt Python 3.11 bây giờ? (Y/N)
    set /p install_python="Nhập lựa chọn của bạn: "
    
    if /i "!install_python!"=="Y" (
        echo.
        echo Đang tải Python 3.11...
        REM Sử dụng Windows Store hoặc winget nếu có
        winget install Python.Python.3.11 -e --source winget 2>nul
        if errorlevel 1 (
            echo.
            echo ❌ Không thể cài đặt Python tự động
            echo Vui lòng tải và cài đặt Python từ: https://www.python.org/
            echo Đảm bảo chọn "Add Python to PATH" khi cài đặt
            pause
            exit /b 1
        )
        echo ✓ Python đã được cài đặt thành công
    ) else (
        echo ❌ Không thể tiếp tục mà không có Python
        pause
        exit /b 1
    )
) else (
    for /f "tokens=*" %%i in ('python --version 2^>^&1') do set python_version=%%i
    echo ✓ !python_version! - OK
)

REM Kiểm tra và tạo Virtual Environment
echo.
echo [2/4] Cài đặt Virtual Environment...
if exist "venv" (
    echo ✓ Virtual Environment đã tồn tại
) else (
    echo Đang tạo Virtual Environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Lỗi tạo Virtual Environment
        pause
        exit /b 1
    )
    echo ✓ Virtual Environment đã tạo thành công
)

REM Kích hoạt Virtual Environment
echo.
echo [3/4] Kích hoạt Virtual Environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Lỗi kích hoạt Virtual Environment
    pause
    exit /b 1
)
echo ✓ Virtual Environment đã được kích hoạt

REM Cài đặt Dependencies
echo.
echo [4/4] Cài đặt thư viện (Dependencies)...
echo Vui lòng chờ, quá trình này có thể mất vài phút...
echo.

if exist "requirements.txt" (
    pip install --upgrade pip setuptools wheel >nul 2>&1
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Lỗi cài đặt dependencies
        pause
        exit /b 1
    )
    echo.
    echo ✓ Tất cả thư viện đã cài đặt thành công
) else (
    echo ⚠️  requirements.txt không tìm thấy
    echo Đang cài đặt các thư viện cơ bản...
    pip install pygame fastapi uvicorn pydantic requests
    echo.
    echo ⚠️  Vui lòng cài đặt các thư viện khác theo cần
)

echo.
echo ╔════════════════════════════════════════╗
echo ║   ✓ SETUP HOÀN TẤT THÀNH CÔNG!        ║
echo ║                                        ║
echo ║  Bây giờ bạn có thể chạy run.bat       ║
echo ║  để khởi động ứng dụng PentaMI        ║
echo ╚════════════════════════════════════════╝
echo.
pause
exit /b 0
