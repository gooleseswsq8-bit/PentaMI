# 📦 PentaMI - Hướng Dẫn Đóng Gói Đầy Đủ

## 🎯 Tổng Quan

Dự án PentaMI đã được chuẩn bị đầy đủ để cài đặt, chạy, đóng gói và phân phối. Dưới đây là các bước chi tiết.

---

## 📋 Danh Sách File Batch Có Sẵn

### 1. **setup.bat** - CÀI ĐẶT LẦN ĐẦU
```bash
setup.bat
```
**Chức năng:**
- ✓ Kiểm tra & cài Python 3.11 (nếu cần)
- ✓ Tạo Virtual Environment
- ✓ Cài đặt tất cả thư viện từ `requirements.txt`

**Khi sử dụng:**
- Lần đầu tiên cài đặt
- Sau khi chạy `uninstall.bat`

---

### 2. **run.bat** - CHẠY ỨNG DỤNG
```bash
run.bat
```
**Chức năng:**
- ✓ Kích hoạt Virtual Environment
- ✓ Chạy `main.py`
- ✓ **HỎI** người dùng có muốn Windows Startup không
  - **Chọn [1]**: Ứng dụng tự động chạy khi Windows khởi động
  - **Chọn [2]**: Chỉ chạy một lần

**Khi sử dụng:**
- Chạy ứng dụng hàng ngày

---

### 3. **package.bat** - ĐÓNG GÓI THÀNH .EXE
```bash
package.bat
```
**Chức năng:**
- ✓ Kiểm tra PyInstaller
- ✓ Xóa build cũ
- ✓ Đóng gói `main.py` thành `PentaMI.exe`
- ✓ Sử dụng `app.ico` làm icon

**Kết quả:**
- `dist/PentaMI.exe` (single file executable)
- Hoặc `dist/PentaMI/` (folder with dependencies)

**Khi sử dụng:**
- Khi muốn chia sẻ ứng dụng
- Khi muốn chạy độc lập mà không cần Python

---

### 4. **install-all.bat** - CÀI ĐẶT + ĐÓNG GÓI HOÀN TOÀN
```bash
install-all.bat
```
**Chức năng:**
- ✓ Chạy tất cả từ setup → package
- ✓ Cài Python (nếu cần)
- ✓ Cài dependencies
- ✓ Đóng gói thành .exe

**Khi sử dụng:**
- Cần setup nhanh từ đầu
- Lần đầu phát triển

**Thời gian:** 5-10 phút (lần đầu)

---

### 5. **create-distribution.bat** - TẠO GÓI PHÂN PHỐI
```bash
create-distribution.bat
```
**Chức năng:**
- ✓ Copy `PentaMI.exe` vào folder phân phối
- ✓ Copy tài liệu (README, QUICKSTART)
- ✓ Tạo `start.bat` để chạy nhanh
- ✓ Tạo timestamp folder: `PentaMI_v1.0.0_[timestamp]`

**Kết quả:**
- Folder `distributions/PentaMI_v1.0.0_[timestamp]/`
- Sẵn để gửi cho người dùng

**Khi sử dụng:**
- Sau khi package.bat hoàn tất
- Trước khi phân phối

---

### 6. **uninstall.bat** - DỌN DẸP
```bash
uninstall.bat
```
**Chức năng:**
- ✓ Xóa Virtual Environment (venv)
- ✓ Xóa build/dist folders
- ✓ Xóa Python cache (__pycache__)
- ✓ Xóa Windows Startup shortcut
- ✗ KHÔNG xóa dữ liệu (memory folder)

**Khi sử dụng:**
- Khi muốn reset ứng dụng
- Để tái cài từ đầu

---

## 🚀 Quy Trình Từng Bước

### **Lần Đầu Tiên (Developer)**
```bash
1. setup.bat           # Cài đặt môi trường
2. run.bat             # Chạy thử ứng dụng
3. [Phát triển...]
4. package.bat         # Đóng gói thành .exe
5. create-distribution.bat  # Tạo gói phân phối
```

### **Phân Phối Cho Người Dùng**
```bash
# Gửi folder từ: distributions/PentaMI_v1.0.0_xxx/
Người dùng chỉ cần:
- Giải nén
- Chạy start.bat hoặc PentaMI.exe
```

### **Cập Nhật Sau**
```bash
1. [Sửa code...]
2. package.bat         # Đóng gói lại
3. create-distribution.bat  # Tạo gói mới
```

---

## 📄 File Hỗ Trợ

### **requirements.txt**
Danh sách tất cả thư viện Python:
```
pygame==2.5.3
fastapi==0.109.0
uvicorn==0.27.0
pydantic==2.5.3
requests==2.31.0
pyinstaller==6.1.0
```

### **README.md**
Tài liệu đầy đủ:
- Mô tả dự án
- Hướng dẫn cài đặt
- Hướng dẫn sử dụng
- Troubleshooting

### **QUICKSTART.md**
Hướng dẫn nhanh:
- Các lệnh cơ bản
- Giải quyết lỗi phổ biến

### **PentaMI.spec**
Cấu hình PyInstaller:
- Sử dụng `app.ico` làm icon
- Add data folders: config, core, handlers, ui, memory

---

## 🔄 Chu Kỳ Phát Triển

```
Lần 1: setup.bat → run.bat → Phát triển → package.bat → create-distribution.bat

Lần 2+: Sửa code → package.bat → create-distribution.bat
```

---

## 💡 Tips & Tricks

### **Nếu Virtual Environment bị lỗi**
```bash
uninstall.bat     # Xóa toàn bộ
setup.bat         # Cài lại
```

### **Nếu muốn cài package mới**
```bash
# Vào Virtual Environment
call venv\Scripts\activate.bat
pip install package_name

# Cập nhật requirements.txt
pip freeze > requirements.txt
```

### **Nếu .exe chạy chậm lần đầu**
- Bình thường, PyInstaller cần thời gian khởi động
- Lần thứ 2 sẽ nhanh hơn

### **Để tạo icon .ico**
- Sử dụng online tool: https://icoconvert.com/
- Hoặc Photoshop/GIMP

---

## 🔧 Cấu Trúc Thư Mục Sau Packaging

```
PentaMI/
├── setup.bat              ← Chạy này lần đầu
├── run.bat                ← Chạy hàng ngày
├── package.bat            ← Tạo .exe
├── install-all.bat        ← Tất cả trong một
├── create-distribution.bat ← Tạo gói phân phối
├── uninstall.bat          ← Dọn dẹp
├── README.md              ← Tài liệu chính
├── QUICKSTART.md          ← Hướng dẫn nhanh
├── requirements.txt       ← Thư viện Python
├── main.py                ← Ứng dụng chính
├── server.py              ← FastAPI server
├── app.ico                ← Icon ứng dụng
├── config/                ← Cấu hình
├── core/                  ← Lõi ứng dụng
├── handlers/              ← Xử lý sự kiện
├── ui/                    ← Giao diện
├── memory/                ← Dữ liệu lưu trữ
├── venv/                  ← Virtual Environment (tự tạo)
├── build/                 ← Build files (tự tạo)
├── dist/                  ← Executable (tự tạo)
└── distributions/         ← Gói phân phối (tự tạo)
```

---

## 🎓 Ví Dụ Thực Tế

### **Ví Dụ 1: Developer cài từ đầu**
```bash
# Máy developer
C:\PentaMI> setup.bat           # 2 phút
C:\PentaMI> run.bat             # Chọn [2]
[Phát triển code...]
C:\PentaMI> package.bat         # 3 phút
C:\PentaMI> create-distribution.bat
# Tạo được: distributions/PentaMI_v1.0.0_202512301430/
```

### **Ví Dụ 2: Người dùng cuối**
```bash
# Tải folder từ developer
C:\Downloads\PentaMI_v1.0.0_202512301430> start.bat
# ✓ Ứng dụng chạy ngay (không cần Python)
```

### **Ví Dụ 3: Cập nhật ứng dụng**
```bash
# Sửa code
C:\PentaMI> package.bat         # Tạo .exe mới
C:\PentaMI> create-distribution.bat
# Gửi folder mới cho người dùng
```

---

## 📞 Hỗ Trợ

Nếu gặp vấn đề:
1. Kiểm tra **QUICKSTART.md**
2. Chạy `uninstall.bat` rồi `setup.bat`
3. Kiểm tra **requirements.txt** có đầy đủ không

---

**Phiên bản**: 1.0.0  
**Cập nhật**: 2025-12-30  
**Tác giả**: Development Team
