# ℹ️ PentaMI - Thông Tin Dự Án

## 📌 Thông Tin Cơ Bản

**Tên Dự Án**: PentaMI  
**Phiên Bản**: 1.0.0  
**Ngày Cập Nhật**: 2025-12-30  
**Loại**: Desktop Application  
**Platform**: Windows 10+  
**Ngôn Ngữ**: Python 3.11+  

---

## 🔧 Stack Công Nghệ

### Backend
- **Python 3.11**
- **FastAPI** - Web Framework
- **Uvicorn** - ASGI Server
- **Pydantic** - Data Validation

### Frontend/GUI
- **Pygame** - Game Engine & GUI
- **Custom UI Components**

### DevOps
- **PyInstaller** - Packaging to .exe
- **Virtual Environment** - Dependency Management
- **Batch Scripts** - Automation

---

## 📁 Cấu Trúc Thư Mục

```
PentaMI/
├── 📝 Tài Liệu
│   ├── README.md                 - Hướng dẫn chi tiết
│   ├── QUICKSTART.md             - Hướng dẫn nhanh
│   ├── DEPLOYMENT_GUIDE.md       - Hướng dẫn đóng gói
│   ├── INFO.md                   - File này
│   └── LICENSE.txt               - Giấy phép
│
├── 🛠️ Scripts Batch
│   ├── setup.bat                 - Cài đặt lần đầu
│   ├── run.bat                   - Chạy ứng dụng
│   ├── package.bat               - Đóng gói .exe
│   ├── install-all.bat           - Cài + Đóng gói
│   ├── create-distribution.bat   - Tạo gói phân phối
│   ├── uninstall.bat             - Dọn dẹp
│   └── cleanup.bat               - Xóa files tạm
│
├── 🐍 Python Files
│   ├── main.py                   - Ứng dụng chính
│   ├── server.py                 - FastAPI backend
│   ├── requirements.txt           - Dependencies
│   └── PentaMI.spec              - PyInstaller config
│
├── 📦 Thư Viện Chính
│   ├── config/                   - Cấu hình
│   │   ├── constants.py
│   │   ├── settings.py
│   │   └── _init_.py
│   ├── core/                     - Lõi ứng dụng
│   │   ├── hotkey.py
│   │   ├── state.py
│   │   ├── window.py
│   │   └── _init_.py
│   ├── handlers/                 - Xử lý sự kiện
│   │   ├── app_handler.py
│   │   ├── event_handler.py
│   │   ├── hotkey_handler.py
│   │   └── _init_.py
│   ├── ui/                       - Giao diện
│   │   ├── components.py
│   │   ├── renderer.py
│   │   ├── themes.py
│   │   └── _init_.py
│   └── memory/                   - Lưu trữ dữ liệu
│       ├── exe.json
│       ├── hotkey.json
│       ├── URL.json
│       └── _init_.py
│
├── 🎨 Resources
│   └── app.ico                   - Icon ứng dụng
│
├── 🔄 Auto-Generated (tự tạo)
│   ├── venv/                     - Virtual Environment
│   ├── build/                    - PyInstaller build
│   ├── dist/                     - Executable output
│   └── distributions/            - Distribution packages
│
└── 📚 Backup
    └── backup/                   - Backup files
```

---

## 🚀 Workflow Chính

### 1️⃣ **Development Workflow**
```
Viết Code
   ↓
run.bat (Test)
   ↓
Sửa/Debug
   ↓
Lặp lại
```

### 2️⃣ **Production Workflow**
```
Code Hoàn Thành
   ↓
setup.bat (Cài dependencies)
   ↓
package.bat (Tạo .exe)
   ↓
create-distribution.bat (Tạo gói phân phối)
   ↓
Chia sẻ distributions/PentaMI_v1.0.0_xxx/
```

---

## 📊 Thống Kê Dự Án

| Chỉ Số | Giá Trị |
|--------|--------|
| **Số File Python** | 15+ |
| **Dòng Code (Core)** | 1000+ |
| **Dependencies** | 6 main |
| **File Config** | 10+ |
| **Batch Scripts** | 7 |
| **Documentation Files** | 4 |

---

## 🔐 Bảo Mật & Performance

### Bảo Mật
- ✓ CORS Enabled (FastAPI)
- ✓ Input Validation (Pydantic)
- ✓ No Hardcoded Secrets
- ✓ Environment Variables Support

### Performance
- ✓ Async Server (Uvicorn)
- ✓ Efficient Window Management
- ✓ Memory-Optimized
- ✓ Multi-threading Support

---

## 📦 Dependencies Chính

```
pygame==2.5.3          # GUI & Graphics
fastapi==0.109.0       # Web Framework
uvicorn==0.27.0        # ASGI Server
pydantic==2.5.3        # Data Validation
requests==2.31.0       # HTTP Client
pyinstaller==6.1.0     # Executable Packaging
```

**Tổng Kích Thước**: ~200MB (với venv)  
**Executable Size**: ~50-100MB (tùy cấu hình)

---

## 🎯 Các Tính Năng Chính

- ✅ GUI Pygame Modern
- ✅ FastAPI Backend
- ✅ Hotkey Support
- ✅ Windows Startup Integration
- ✅ Config Management
- ✅ State Management
- ✅ Custom Themes
- ✅ RESTful API

---

## 🐛 Known Issues & Limitations

| Issue | Status | Workaround |
|-------|--------|-----------|
| Slow first load | ⚠️ Normal | Thêm code optimization |
| High RAM usage | ⚠️ Normal | Optimize pygame rendering |
| Large .exe size | ⚠️ Normal | Use UPX compression |

---

## 📈 Roadmap

- [ ] v1.1 - Optimize performance
- [ ] v1.2 - Add more themes
- [ ] v2.0 - Web interface
- [ ] v2.1 - Mobile companion app

---

## 🤝 Contribution

Dự án này là private. Để contribute:
1. Fork repository
2. Create feature branch
3. Submit pull request

---

## 📞 Liên Hệ & Support

**Email**: [support email]  
**Website**: [website url]  
**Issues**: Report tại [issues page]  

---

## 📜 Changelog

### v1.0.0 (2025-12-30)
- ✅ Initial Release
- ✅ Setup & Run Scripts
- ✅ PyInstaller Packaging
- ✅ Distribution System

---

## 🙏 Cảm Ơn

Cảm ơn tất cả những người đóng góp và hỗ trợ dự án này.

**Phát triển bởi**: Development Team  
**Phiên bản**: 1.0.0  
**Cập nhật lần cuối**: 2025-12-30  

---

*Tài liệu này được tự động tạo. Để cập nhật thông tin, vui lòng liên hệ với team phát triển.*
