@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM ============================================
REM   PentaMI - GitHub Push Helper
REM   Công cụ hỗ trợ đẩy code lên GitHub
REM ============================================

title PentaMI - GitHub Push Helper

:main_menu
cls
echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║      PENTAMI - GITHUB PUSH HELPER                ║
echo ║   Công Cụ Đẩy Dự Án Lên GitHub                   ║
echo ╚═══════════════════════════════════════════════════╝
echo.
echo.
echo   [1] 📋 Xem Hướng Dẫn
echo   [2] 🔗 Thêm Remote GitHub
echo   [3] 🚀 Đẩy Lên GitHub
echo   [4] 📊 Kiểm Tra Status
echo   [5] 📖 Xem Git Status Chi Tiết
echo   [0] ❌ Thoát
echo.
echo.
set /p choice="Nhập lựa chọn (0-5): "

if "!choice!"=="1" goto show_guide
if "!choice!"=="2" goto add_remote
if "!choice!"=="3" goto push_to_github
if "!choice!"=="4" goto check_status
if "!choice!"=="5" goto detailed_status
if "!choice!"=="0" goto exit_app
goto invalid

:show_guide
cls
echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║        HƯỚNG DẪN ĐẨYCODE LÊN GITHUB              ║
echo ╚═══════════════════════════════════════════════════╝
echo.
echo.
echo BƯỚC 1: TẠO REPOSITORY TẠI GITHUB
echo ─────────────────────────────────
echo 1. Đi tới: https://github.com/new
echo 2. Tên repository: PentaMI
echo 3. Mô tả: Professional Desktop Application with Python
echo 4. Chọn: Public hoặc Private
echo 5. ĐỪ cài README, .gitignore (đã có sẵn)
echo 6. Nhấp: Create Repository
echo.

echo BƯỚC 2: THÊMREMOTE URL
echo ────────────────────────
echo Sau khi tạo, bạn sẽ thấy URL:
echo   https://github.com/YOUR_USERNAME/PentaMI.git
echo.
echo Chọn lựa chọn [2] để thêm URL này
echo.

echo BƯỚC 3: ĐẨYLÊN GITHUB
echo ────────────────────────
echo Chọn lựa chọn [3] để đẩy code
echo.

echo BƯỚC 4: XÁCTHỰC
echo ────────────────────────
echo • Nhập GitHub username
echo • Nhập GitHub token hoặc password
echo.
echo Để tạo token:
echo   1. https://github.com/settings/tokens
echo   2. Nhấp: Generate new token
echo   3. Chọn: repo scope
echo   4. Sao chép token
echo   5. Dùng token làm password
echo.

echo.
pause
goto main_menu

:add_remote
cls
echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║         THÊM REMOTE GITHUB URL                    ║
echo ╚═══════════════════════════════════════════════════╝
echo.
echo Trước tiên, vui lòng tạo repository tại:
echo   https://github.com/new
echo.
echo Sau đó, nhập GitHub URL của bạn:
echo Ví dụ: https://github.com/YOUR_USERNAME/PentaMI.git
echo.
set /p github_url="Nhập GitHub URL (hoặc Enter để bỏ qua): "

if "!github_url!"=="" (
    echo Đã bỏ qua
    timeout /t 2 >nul
    goto main_menu
)

echo.
echo ⏳ Đang thêm remote...
git remote remove origin 2>nul
git remote add origin "!github_url!"

if errorlevel 1 (
    echo ❌ Lỗi khi thêm remote
    pause
    goto main_menu
)

echo ✓ Remote được thêm thành công!
echo URL: !github_url!
echo.
pause
goto main_menu

:push_to_github
cls
echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║         ĐẨY CODE LÊN GITHUB                       ║
echo ╚═══════════════════════════════════════════════════╝
echo.

REM Kiểm tra remote
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo ❌ Lỗi: Remote GitHub chưa được cấu hình
    echo.
    echo Vui lòng chọn [2] để thêm remote trước
    echo.
    pause
    goto main_menu
)

echo ⏳ Đang đẩy code...
echo.

git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo ❌ Lỗi khi đẩy code
    echo.
    echo Có thể nguyên nhân:
    echo • Remote URL sai
    echo • Thiếu xác thực (GitHub token/password)
    echo • Không có quyền truy cập repository
    echo.
    pause
    goto main_menu
)

echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║         ✓ ĐẨY THÀNH CÔNG!                         ║
echo ║                                                   ║
echo ║   Code đã được đẩy lên GitHub                    ║
echo ║   Xem tại: https://github.com/YOUR_USERNAME/     ║
echo ║                          PentaMI                   ║
echo ╚═══════════════════════════════════════════════════╝
echo.
pause
goto main_menu

:check_status
cls
echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║      KIỂM TRA GIT STATUS                          ║
echo ╚═══════════════════════════════════════════════════╝
echo.

echo Git Remote:
git remote -v
echo.

echo Git Branch:
git branch
echo.

echo Lần Commit Gần Nhất:
git log --oneline -5
echo.

pause
goto main_menu

:detailed_status
cls
echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║      GIT STATUS CHI TIẾT                          ║
echo ╚═══════════════════════════════════════════════════╝
echo.

git status
echo.
pause
goto main_menu

:invalid
echo.
echo ❌ Lựa chọn không hợp lệ
echo.
timeout /t 2 >nul
goto main_menu

:exit_app
echo.
echo Tạm biệt! 👋
echo.
timeout /t 1 >nul
exit /b 0
