import json
import os
from config.constants import SECTORS_PER_PAGE

class AppSettings:
    def __init__(self):
        self.custom_modifiers = set()
        self.custom_key = None
        self.ui_center = (0, 0)
        self.visible = True
        self.is_setting_mode = False
        self.load_from_json()
        
    def reset_custom_hotkey(self):
        self.custom_modifiers.clear()
        self.custom_key = None
        self.clear_json()
        
    def load_from_json(self):
        try:
            os.makedirs("memory", exist_ok=True)
            json_path = "memory/hotkey.json"
            if os.path.exists(json_path):
                with open(json_path, 'r') as f:
                    data = json.load(f)
                if data.get("custom_modifiers"):
                    self.custom_modifiers = set(data["custom_modifiers"])
                else:
                    self.custom_modifiers = set()
                self.custom_key = data.get("custom_key")
        except Exception as e:
            print(f"Error loading hotkey: {e}")
            self.custom_modifiers = set()
            self.custom_key = None
            
    def save_to_json(self):
        try:
            os.makedirs("memory", exist_ok=True)
            data = {
                "custom_modifiers": list(self.custom_modifiers),
                "custom_key": self.custom_key
            }
            with open("memory/hotkey.json", 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving hotkey: {e}")
            
    def clear_json(self):
        try:
            if os.path.exists("memory/hotkey.json"):
                with open("memory/hotkey.json", 'w') as f:
                    json.dump({"custom_modifiers": [], "custom_key": None}, f)
        except Exception:
            pass

class ExeManager:
    def __init__(self):
        self.data = {}
        self.total_pages = 1
        self.load_exe_json()
        
    def load_exe_json(self):
        """Tải dữ liệu exe/icon từ JSON với đa trang"""
        try:
            os.makedirs("memory", exist_ok=True)
            path = "memory/exe.json"
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    self.data = json.load(f)
                # Tính số trang
                max_index = max([int(k) for k in self.data.keys()]) if self.data else 0
                self.total_pages = max(1, (max_index // SECTORS_PER_PAGE) + 1)
            else:
                self.data = {}
                self.total_pages = 1
        except Exception as e:
            print(f"Error loading exe.json: {e}")
            self.data = {}
            self.total_pages = 1

    def save_exe_json(self):
        """Lưu dữ liệu hiện tại vào JSON"""
        try:
            os.makedirs("memory", exist_ok=True)
            with open("memory/exe.json", 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving exe.json: {e}")

    def get_info(self, global_index):
        """Lấy thông tin theo global index"""
        return self.data.get(str(global_index), {"icon_path": None, "exe_path": None})

    def update_info(self, global_index, icon_path=None, exe_path=None):
        idx_str = str(global_index)
        if idx_str not in self.data:
            self.data[idx_str] = {"icon_path": None, "exe_path": None}
        
        # Hỗ trợ thêm file types
        if exe_path:
            # DEBUG
            print(f"[EXE_MANAGER] Updating exe_path: {exe_path}")
            print(f"[EXE_MANAGER] Is dir: {os.path.isdir(exe_path)}")
            print(f"[EXE_MANAGER] Is file: {os.path.isfile(exe_path)}")
            
            # Kiểm tra loại file
            if os.path.isfile(exe_path):
                ext = os.path.splitext(exe_path)[1].lower()
                # Hỗ trợ thêm file types
                supported_ext = ['.exe', '.lnk', '.bat', '.cmd', '.ps1', 
                            '.txt', '.doc', '.docx', '.pdf', '.jpg', 
                            '.png', '.mp3', '.mp4', '.zip', '.rar',
                            '.xlsx', '.pptx', '.html', '.py', '.js']
                if ext in supported_ext:
                    self.data[idx_str]["exe_path"] = exe_path
                    print(f"[EXE_MANAGER] File accepted: {ext}")
                else:
                    print(f"[EXE_MANAGER] Unsupported file type: {ext}")
                    return False
            elif os.path.isdir(exe_path):
                # Đây là folder
                self.data[idx_str]["exe_path"] = exe_path
                print(f"[EXE_MANAGER] Folder accepted")
            else:
                print(f"[EXE_MANAGER] Path not found: {exe_path}")
                return False
        
        if icon_path:
            self.data[idx_str]["icon_path"] = icon_path
            print(f"[EXE_MANAGER] Icon path set: {icon_path}")
            
        self.save_exe_json()
        print(f"[EXE_MANAGER] Data saved successfully")
        return True
    
    def delete_info(self, global_index):
        """Xóa dữ liệu của sector chỉ định"""
        idx_str = str(global_index)
        if idx_str in self.data:
            del self.data[idx_str]
            self.save_exe_json()
            print(f"Deleted info for sector {global_index}")
            
    def get_sectors_for_page(self, page):
        """Lấy tất cả sectors cho một trang"""
        sectors = []
        start_index = page * SECTORS_PER_PAGE
        for i in range(SECTORS_PER_PAGE):
            global_index = start_index + i
            sectors.append(self.get_info(global_index))
        return sectors

class URLManager:
    def __init__(self, json_path="memory/URL.json"):
        self.json_path = json_path
        self.data = {}
        self.load_data()
    
    def load_data(self):
        """Tải dữ liệu từ URL.json với đa trang"""
        try:
            if os.path.exists(self.json_path):
                with open(self.json_path, 'r', encoding='utf-8') as f:
                    self.data = json.load(f)
            else:
                # Tạo file mới nếu chưa tồn tại
                self.data = {}
                self.save_data()
        except Exception as e:
            print(f"Error loading URL data: {e}")
            self.data = {}
    
    def save_data(self):
        """Lưu dữ liệu vào URL.json"""
        try:
            os.makedirs(os.path.dirname(self.json_path), exist_ok=True)
            with open(self.json_path, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving URL data: {e}")
    
    def get_info(self, global_index):
        """Lấy thông tin của sector theo global index"""
        key = str(global_index + 1)  # Vẫn giữ +1 để tương thích với format cũ
        if key in self.data:
            info = self.data[key]
            return {
                "url": info.get("url"),
                "name": info.get("name"),
                "tracking": info.get("tracking", False),
                "last_state": info.get("last_state")
            }
        return {"url": None, "name": None, "tracking": False, "last_state": None}
    
    def update_info(self, global_index, url=None, name=None, tracking=None, last_state=None):
        """Cập nhật thông tin sector"""
        key = str(global_index + 1)
        if key not in self.data:
            self.data[key] = {"url": None, "name": None, "tracking": False, "last_state": None}
        
        if url is not None:
            self.data[key]["url"] = url
        if name is not None:
            self.data[key]["name"] = name
        if tracking is not None:
            self.data[key]["tracking"] = tracking
        if last_state is not None:
            self.data[key]["last_state"] = last_state
        
        self.save_data()
        return True
    
    def delete_info(self, global_index):
        """Xóa thông tin sector (reset về mặc định)"""
        key = str(global_index + 1)
        self.data[key] = {"url": None, "name": None, "tracking": False, "last_state": None}
        self.save_data()
        return True
    
    def get_sectors_for_page(self, page):
        """Lấy tất cả sectors cho một trang"""
        sectors = []
        start_index = page * SECTORS_PER_PAGE
        for i in range(SECTORS_PER_PAGE):
            global_index = start_index + i
            sectors.append(self.get_info(global_index))
        return sectors