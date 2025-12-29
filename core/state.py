import time
from config.constants import SECTORS_PER_PAGE
class AppState:
    def __init__(self):
        self.visible = True
        self.editing_index = None
        self.is_url_mode = False
        self.input_active = False
        self.input_text = ""
        self.is_setting_mode = False
        self.key_combination_detected = False
        self.detected_modifiers = set()
        self.detected_key = None
        self.center_fade = 0.0
        self.last_toggle_time = 0
        
        # Multi-page system
        self.current_page = 0
        self.total_pages = 1  # Luôn có ít nhất 1 trang
        self.show_page_indicator = False
        self.page_indicator_time = 0
        
        # Center circle interactions
        self.center_click_time = 0
        self.center_click_pos = (0, 0)
        
        # Theo dõi sự thay đổi trang
        self.page_changed = False

    def can_toggle(self):
        return time.time() - self.last_toggle_time > 0.3

    def record_toggle(self):
        self.last_toggle_time = time.time()

    def update_center_fade(self, is_hovered, fade_speed):
        if is_hovered:
            self.center_fade = min(1.0, self.center_fade + fade_speed)
        else:
            self.center_fade = max(0.0, self.center_fade - fade_speed)

    def next_page(self):
        if self.current_page < self.total_pages - 1:
            self.current_page += 1
            self.show_page_indicator = True
            self.page_indicator_time = time.time()
            self.page_changed = True
            return True
        return False

    def prev_page(self):
        if self.current_page > 0:
            self.current_page -= 1
            self.show_page_indicator = True
            self.page_indicator_time = time.time()
            self.page_changed = True
            return True
        return False

    def add_new_page(self):
        """Thêm trang mới"""
        self.total_pages += 1
        self.current_page = self.total_pages - 1
        self.show_page_indicator = True
        self.page_indicator_time = time.time()
        self.page_changed = True
        print(f"[PAGE] Added new page {self.current_page + 1}/{self.total_pages}")
        return True

    def remove_current_page(self):
        """Xóa trang hiện tại (nếu không phải trang duy nhất)"""
        if self.total_pages > 1:
            print(f"[PAGE] Removing page {self.current_page + 1}")
            self.total_pages -= 1
            if self.current_page >= self.total_pages:
                self.current_page = self.total_pages - 1
            self.show_page_indicator = True
            self.page_indicator_time = time.time()
            self.page_changed = True
            return True
        return False

    def get_global_sector_index(self, local_index):
        """Chuyển đổi index local (0-4) sang global index"""
        return self.current_page * SECTORS_PER_PAGE + local_index

    def get_local_sector_index(self, global_index):
        """Chuyển đổi global index sang local index (0-4)"""
        return global_index % SECTORS_PER_PAGE

    def get_page_from_global(self, global_index):
        """Lấy số trang từ global index"""
        return global_index // SECTORS_PER_PAGE
    
    def reset_page_changed_flag(self):
        """Reset cờ thay đổi trang"""
        self.page_changed = False