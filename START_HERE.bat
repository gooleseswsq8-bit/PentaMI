@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM ============================================
REM   PentaMI - START HERE
REM   Điểm bắt đầu chính cho mọi người dùng
REM ============================================

title PentaMI - Start Here

:main_menu
cls
echo.
echo ╔════════════════════════════════════════╗
echo ║          🚀 PENTAMI - START HERE       ║
echo ║     Chọn hành động bạn muốn thực hiện   ║
echo ╚════════════════════════════════════════╝
echo.
echo.
echo   [1] ⚡ NHANH NHẤT: Cài đặt + Chạy
echo   [2] ⚙️  Chỉ Cài Đặt (setup)
echo   [3] 🚀 Chỉ Chạy Ứng Dụng (run)
echo   [4] 📦 Đóng Gói thành Executable
echo   [5] 🎁 Tạo Gói Phân Phối
echo   [6] 🧹 Dọn Dẹp & Gỡ Cài Đặt
echo   [7] 📖 Xem Tài Liệu
echo   [0] ❌ Thoát
echo.
echo.
set /p choice="Nhập lựa chọn (0-7): "

if "!choice!"=="1" goto install_and_run
if "!choice!"=="2" goto setup_only
if "!choice!"=="3" goto run_only
if "!choice!"=="4" goto package_only
if "!choice!"=="5" goto distribution
if "!choice!"=="6" goto cleanup
if "!choice!"=="7" goto docs
if "!choice!"=="0" goto exit_app
goto invalid

:install_and_run
echo.
echo ⏳ Đang cài đặt và chạy...
call install-all.bat
goto main_menu

:setup_only
echo.
echo ⏳ Đang cài đặt môi trường...
call setup.bat
goto main_menu

:run_only
echo.
echo ⏳ Đang chạy ứng dụng...
call run.bat
goto main_menu

:package_only
echo.
echo ⏳ Đang đóng gói ứng dụng...
call package.bat
goto main_menu

:distribution
echo.
echo ⏳ Đang tạo gói phân phối...
call create-distribution.bat
goto main_menu

:cleanup
echo.
echo ⏳ Đang dọn dẹp ứng dụng...
call uninstall.bat
goto main_menu

:docs
cls
echo.
echo ╔════════════════════════════════════════╗
echo ║          📖 TÀI LIỆU CÓ SẴN             ║
echo ╚════════════════════════════════════════╝
echo.
echo   [1] README.md - Tài liệu chi tiết
echo   [2] QUICKSTART.md - Hướng dẫn nhanh
echo   [3] DEPLOYMENT_GUIDE.md - Hướng dẫn đóng gói
echo   [4] INFO.md - Thông tin dự án
echo   [5] LICENSE.txt - Giấy phép
echo   [0] Quay lại
echo.
set /p doc_choice="Nhập lựa chọn: "

if "!doc_choice!"=="1" start notepad README.md
if "!doc_choice!"=="2" start notepad QUICKSTART.md
if "!doc_choice!"=="3" start notepad DEPLOYMENT_GUIDE.md
if "!doc_choice!"=="4" start notepad INFO.md
if "!doc_choice!"=="5" start notepad LICENSE.txt
if "!doc_choice!"=="0" goto main_menu

echo Mở file...
timeout /t 1 >nul
goto docs

:invalid
echo.
echo ❌ Lựa chọn không hợp lệ. Vui lòng thử lại.
timeout /t 2 >nul
goto main_menu

:exit_app
echo.
echo Tạm biệt! 👋
timeout /t 1 >nul
exit /b 0
