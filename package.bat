@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM ============================================
REM   PentaMI - Packaging Script
REM   Đóng gói ứng dụng thành executable
REM ============================================

title PentaMI - Packaging

echo.
echo ╔════════════════════════════════════════╗
echo ║     PENTAMI - PACKAGING APPLICATION    ║
echo ║   Đóng gói ứng dụng thành Executable   ║
echo ╚════════════════════════════════════════╝
echo.

REM Kiểm tra Virtual Environment
if not exist "venv\Scripts\activate.bat" (
    echo ❌ Lỗi: Virtual Environment không tìm thấy
    echo Vui lòng chạy setup.bat trước
    pause
    exit /b 1
)

REM Kích hoạt Virtual Environment
call venv\Scripts\activate.bat

REM Kiểm tra PyInstaller
echo [1/3] Kiểm tra PyInstaller...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo ⏳ Cài đặt PyInstaller...
    pip install pyinstaller
)
echo ✓ PyInstaller - OK

REM Kiểm tra file app.ico
echo.
echo [2/3] Kiểm tra resources...
if not exist "app.ico" (
    echo ⚠️  Cảnh báo: app.ico không tìm thấy
    echo Ứng dụng sẽ sử dụng icon mặc định
    echo.
) else (
    echo ✓ app.ico - OK
)

REM Xóa build cũ
if exist "build" (
    echo.
    echo ⏳ Xóa build folder cũ...
    rmdir /s /q build >nul 2>&1
)
if exist "dist" (
    rmdir /s /q dist >nul 2>&1
)

REM Chạy PyInstaller
echo.
echo [3/3] Đang đóng gói ứng dụng...
echo ⏳ Quá trình này có thể mất 2-5 phút...
echo.

if exist "PentaMI.spec" (
    pyinstaller PentaMI.spec
) else (
    echo ⚠️  PentaMI.spec không tìm thấy
    echo Tạo từ main.py...
    pyinstaller --onefile --windowed --icon=app.ico --add-data "config:config" --add-data "core:core" --add-data "handlers:handlers" --add-data "ui:ui" --add-data "memory:memory" main.py
)

if errorlevel 1 (
    echo.
    echo ❌ Lỗi packaging
    pause
    exit /b 1
)

echo.
echo ╔════════════════════════════════════════╗
echo ║   ✓ PACKAGING HOÀN TẤT THÀNH CÔNG!    ║
echo ║                                        ║
echo ║  Executable nằm tại: dist/PentaMI/    ║
echo ║  Hoặc: dist/PentaMI.exe                ║
echo ╚════════════════════════════════════════╝
echo.
echo Bạn có muốn mở thư mục dist không? (Y/N)
set /p open_folder="Nhập lựa chọn: "
if /i "!open_folder!"=="Y" (
    start explorer.exe dist
)

pause
exit /b 0
