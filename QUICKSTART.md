# 🚀 PentaMI - Hướng Dẫn Nhanh

## ⚡ Hướng Dẫn Cài Đặt & Chạy Nhanh Nhất

### Lần Đầu Tiên
```bash
setup.bat
```
Chọn "Y" để cài Python (nếu cần) → Chờ cài đặt xong

### Chạy Ứng Dụng
```bash
run.bat
```
Chọn:
- **[1]** - Khởi động tự động khi Windows chạy
- **[2]** - Chỉ chạy một lần

---

## 📦 Đóng Gói thành Executable (tùy chọn)

```bash
package.bat
```

Kết quả: `dist/PentaMI.exe` (hoặc `dist/PentaMI/`)

---

## 🧹 Dọn Dẹp/Gỡ Cài Đặt

```bash
uninstall.bat
```

---

## 📁 Các File Quan Trọng

| File | Mô Tả |
|------|-------|
| `setup.bat` | Cài đặt môi trường, Python, thư viện |
| `run.bat` | Chạy ứng dụng + Tùy chọn Windows Startup |
| `package.bat` | Đóng gói thành .exe |
| `uninstall.bat` | Dọn dẹp toàn bộ |
| `requirements.txt` | Danh sách thư viện Python |
| `README.md` | Tài liệu chi tiết |

---

## 🔧 Troubleshooting

### Lỗi "Python không tìm thấy"
→ Chạy `setup.bat` để cài đặt Python

### Lỗi "Module không tìm thấy"
→ Xóa folder `venv`, chạy `uninstall.bat` rồi `setup.bat`

### Ứng dụng chạy chậm
→ Đóng các chương trình không cần thiết

---

## 💡 Tips

- Lần đầu chạy hãy để ứng dụng chạy một vài giây để server khởi động
- Nếu cần chạy server API riêng, hãy chạy `python server.py`
- Virtual Environment nằm trong folder `venv/`

---

**Phiên bản**: 1.0.0  
**Cập nhật**: 2025-12-30
