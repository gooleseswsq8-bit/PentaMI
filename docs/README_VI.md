# PentaMI - Ứng Dụng Desktop Chuyên Nghiệp 🚀

**Tiếng Việt** | [English](./README_EN.md) | [日本語](./README_JA.md)

---

## 📋 Tổng Quan

PentaMI là một ứng dụng desktop chuyên nghiệp được phát triển bằng Python, kết hợp GUI hiện đại với Pygame và backend FastAPI hiệu suất cao.

### ✨ Tính Năng Chính

- 🎮 **GUI Pygame Hiện Đại** - Giao diện thân thiện với người dùng
- 🚀 **API Hiệu Suất Cao** - Backend FastAPI với hỗ trợ async
- ⌨️ **Hỗ Trợ Hotkey Tùy Chỉnh** - Các phím tắt có thể tùy chỉnh
- 🔄 **Quản Lý Trạng Thái** - Xử lý trạng thái ứng dụng mạnh mẽ
- 📦 **Cấu Hình Linh Hoạt** - Quản lý cấu hình dễ dàng
- 🌐 **Hỗ Trợ WebSocket** - Giao tiếp thời gian thực
- 🪟 **Tích Hợp Windows Startup** - Tính năng khởi động tự động
- 📦 **Đóng Gói Chuyên Nghiệp** - Phân phối .exe đơn lẻ

---

## 🛠️ Yêu Cầu Hệ Thống

- **Hệ Điều Hành**: Windows 10 trở lên
- **RAM**: Tối thiểu 2GB
- **Dung Lượng**: 500MB dung lượng trống
- **Python**: 3.11+ (cài đặt tự động)

---

## 📥 Cài Đặt

### Bước 1: Chạy Setup
```bash
setup.bat
```

Tập lệnh sẽ tự động:
- ✓ Kiểm tra và cài Python 3.11 (nếu cần)
- ✓ Tạo Virtual Environment
- ✓ Cài đặt tất cả dependencies

### Bước 2: Chạy Ứng Dụng
```bash
run.bat
```

Ứng dụng sẽ hỏi bạn có muốn khởi động tự động cùng Windows không.

---

## 🚀 Bắt Đầu Nhanh

### Tùy Chọn 1: Sử Dụng Menu Chính (Khuyến Nghị)
```bash
START_HERE.bat
```

Các tùy chọn menu:
- `[1]` Cài đặt + Chạy (nhanh nhất)
- `[2]` Chỉ cài đặt
- `[3]` Chỉ chạy
- `[4]` Đóng gói thành .exe
- `[5]` Tạo gói phân phối
- `[6]` Dọn dẹp
- `[7]` Xem tài liệu

### Tùy Chọn 2: Lệnh Trực Tiếp
```bash
# Lần đầu
setup.bat

# Mỗi lần chạy
run.bat

# Tạo file thực thi
package.bat
```

### Tùy Chọn 3: Setup Nhanh Toàn Bộ
```bash
install-all.bat
```

---

## 💻 Cách Sử Dụng

### Chạy Ứng Dụng
1. Thực thi `run.bat`
2. Ứng dụng sẽ hỏi về khởi động tự động Windows
   - Chọn `[1]` để tự động chạy khi Windows khởi động
   - Chọn `[2]` để chỉ chạy lần này

### Cấu Hình
Chỉnh sửa các file trong thư mục `config/`:
- `constants.py` - Hằng số ứng dụng
- `settings.py` - Cài đặt ứng dụng

### Biến Môi Trường
- `PENTAMI_BASE_DIR` - Thư mục cơ sở của ứng dụng
- `PENTAMI_ENV` - Chế độ chạy (development/production)

---

## 📁 Cấu Trúc Dự Án

```
PentaMI/
├── docs/
│   ├── README_EN.md        # Tài liệu tiếng Anh
│   ├── README_JA.md        # Tài liệu tiếng Nhật
│   ├── README_VI.md        # File này
│   └── DEPLOYMENT_GUIDE.md # Hướng dẫn triển khai
├── config/
│   ├── constants.py        # Hằng số
│   ├── settings.py         # Cài đặt
│   └── _init_.py
├── core/
│   ├── hotkey.py           # Quản lý hotkey
│   ├── state.py            # Quản lý trạng thái
│   ├── window.py           # Quản lý cửa sổ
│   └── _init_.py
├── handlers/
│   ├── app_handler.py      # Xử lý ứng dụng
│   ├── event_handler.py    # Xử lý sự kiện
│   ├── hotkey_handler.py   # Xử lý hotkey
│   └── _init_.py
├── ui/
│   ├── components.py       # Thành phần giao diện
│   ├── renderer.py         # Công cụ render
│   ├── themes.py           # Chủ đề
│   └── _init_.py
├── memory/
│   ├── exe.json            # Danh sách thực thi
│   ├── hotkey.json         # Ánh xạ hotkey
│   ├── URL.json            # URL
│   └── _init_.py
├── main.py                 # Điểm vào chính
├── server.py               # Server FastAPI
├── requirements.txt        # Dependencies Python
└── [Tập Lệnh Batch]
    ├── START_HERE.bat
    ├── setup.bat
    ├── run.bat
    ├── package.bat
    ├── install-all.bat
    ├── create-distribution.bat
    └── uninstall.bat
```

---

## 🔧 Phát Triển

### Thêm Thư Viện Phụ Thuộc
```bash
# Kích hoạt virtual environment
call venv\Scripts\activate.bat

# Cài đặt gói
pip install package_name

# Cập nhật requirements.txt
pip freeze > requirements.txt
```

### Tạo File Thực Thi
```bash
package.bat
```

Kết quả: `dist/PentaMI.exe` hoặc `dist/PentaMI/`

### Tạo Gói Phân Phối
```bash
create-distribution.bat
```

Kết quả: `distributions/PentaMI_v1.0.0_[timestamp]/`

---

## 🐛 Khắc Phục Sự Cố

### Lỗi "Python không được tìm thấy"
- Chạy `setup.bat` để cài Python 3.11
- Đảm bảo Python được thêm vào PATH

### Lỗi "Module không tìm thấy"
```bash
uninstall.bat  # Dọn dẹp
setup.bat      # Tái cài
```

### Ứng dụng chạy chậm
- Đóng các ứng dụng không cần thiết
- Kiểm tra tài nguyên hệ thống
- Khởi động lại ứng dụng

### Cổng 8000 đang được sử dụng
- Đóng các ứng dụng khác sử dụng cổng 8000
- Hoặc thay đổi cổng trong `server.py`

---

## 📦 Thư Viện Python

| Gói | Phiên Bản | Mục Đích |
|-----|-----------|---------|
| pygame | 2.5.3 | Giao diện & Đồ họa |
| fastapi | 0.109.0 | Web framework |
| uvicorn | 0.27.0 | ASGI server |
| pydantic | 2.5.3 | Xác thực dữ liệu |
| requests | 2.31.0 | HTTP client |
| pyinstaller | 6.1.0 | Đóng gói thành .exe |

---

## 🔄 Tham Chiếu Tập Lệnh Batch

| Tập Lệnh | Mục Đích | Cách Sử Dụng |
|----------|---------|-------------|
| START_HERE.bat | Menu chính | `START_HERE.bat` |
| setup.bat | Cài dependencies | `setup.bat` |
| run.bat | Chạy ứng dụng | `run.bat` |
| package.bat | Tạo .exe | `package.bat` |
| install-all.bat | Setup + Đóng gói | `install-all.bat` |
| create-distribution.bat | Tạo phân phối | `create-distribution.bat` |
| uninstall.bat | Dọn dẹp | `uninstall.bat` |

---

## 📊 Quy Trình Làm Việc

### Lần Đầu (Nhà Phát Triển)
```
1. START_HERE.bat → [1] Cài đặt + Chạy
2. Phát triển code...
3. START_HERE.bat → [4] Đóng gói
4. START_HERE.bat → [5] Tạo phân phối
5. Chia sẻ folder distributions/PentaMI_v1.0.0_xxx/
```

### Cập Nhật Thường Xuyên
```
1. Sửa code
2. START_HERE.bat → [4] Đóng gói
3. START_HERE.bat → [5] Tạo phân phối
4. Chia sẻ folder mới
```

### Dành Cho Người Dùng Cuối
```
1. Nhận folder distributions/PentaMI_v1.0.0_xxx/
2. Chạy start.bat hoặc PentaMI.exe
3. ✓ Ứng dụng chạy (không cần Python)
```

---

## 🤝 Đóng Góp

Chúng tôi hoan nghênh các đóng góp! Vui lòng:

1. Fork repository
2. Tạo feature branch
3. Thực hiện thay đổi
4. Gửi pull request

Đối với các thay đổi lớn, vui lòng mở issue trước để thảo luận.

---

## 📝 Giấy Phép

Dự án này được cấp phép theo MIT License - xem [LICENSE.txt](../LICENSE.txt) để biết chi tiết.

---

## 📞 Hỗ Trợ

- 📧 Email: [support email]
- 🐛 Issues: [GitHub Issues](../../issues)
- 💬 Discussions: [GitHub Discussions](../../discussions)

---

## 👥 Tác Giả

**Nhóm Phát Triển**
- Nhà phát triển chính: [Tên]
- Những người đóng góp: [Tên]

---

## 🎯 Lộ Trình Phát Triển

- [ ] v1.1 - Tối ưu hóa hiệu suất
- [ ] v1.2 - Thêm chủ đề
- [ ] v2.0 - Giao diện Web
- [ ] v2.1 - Ứng dụng bạn hàng di động

---

## 📚 Tài Nguyên Bổ Sung

- [Hướng Dẫn Triển Khai](./DEPLOYMENT_GUIDE.md) - Hướng dẫn chi tiết
- [Hướng Dẫn Nhanh](./QUICKSTART.md) - Tham chiếu nhanh
- [Thông Tin Dự Án](./INFO.md) - Thông tin dự án
- [Hướng Dẫn Đóng Góp](../CONTRIBUTING.md) - Cách đóng góp

---

**Phiên Bản**: 1.0.0  
**Cập Nhật**: 2025-12-30  
**Trạng Thái**: ✅ Sẵn Sàng Sản Xuất

---

**⭐ Nếu bạn thấy dự án này hữu ích, vui lòng cho nó một ngôi sao!**
