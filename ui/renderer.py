import math
import pygame
import time
from config.constants import *


class UIRenderer:
    def __init__(self, screen, colors, fonts, geometry):
        self.screen = screen
        self.colors = colors
        self.fonts = fonts
        self.geometry = geometry
        self.triangles = []
        
    def init_triangles(self, num_sides, exe_manager=None):
        from .components import TrianglePart
        self.triangles = []
        for i in range(num_sides):
            tri = TrianglePart(i, self.geometry)
            if exe_manager:
                info = exe_manager.get_info(i)
                tri.load_data(info["icon_path"], info["exe_path"])
            self.triangles.append(tri)
    
    def reset_triangles(self):
        """Reset tất cả triangles về trạng thái ban đầu"""
        for tri in self.triangles:
            tri.reset_all()
    
    def reload_triangle_data(self, local_index, exe_info, url_info):
        """Load lại dữ liệu cho một triangle cụ thể"""
        tri = self.triangles[local_index]
        tri.reset_all()
        
        if exe_info["exe_path"] or exe_info["icon_path"]:
            tri.load_data(exe_info["icon_path"], exe_info["exe_path"])
        
        if url_info["url"]:
            tri.load_url_data(
                url_info["url"],
                url_info["name"],
                url_info["tracking"],
                url_info["last_state"]
            )
    
    def draw_main_ui(self, mouse_pos, ui_center, center_fade, is_setting_mode, app_state=None):
        dx, dy = mouse_pos[0] - ui_center[0], mouse_pos[1] - ui_center[1]
        dist = math.hypot(dx, dy)
        is_center_hovered = dist < self.geometry.center_circle_radius
        m_angle = (math.atan2(dy, dx) + math.pi/2) % (2 * math.pi)

        for i, tri in enumerate(self.triangles):
            angle_step = 2 * math.pi / len(self.triangles)
            is_tri_hovered = (self.geometry.center_circle_radius <= dist < self.geometry.radius + 10) and \
                            (i * angle_step <= m_angle < (i + 1) * angle_step)
            
            tri.update(is_tri_hovered, is_center_hovered, is_setting_mode, 1.0 / (0.4 * 60))
            
            tri.draw(self.screen, ui_center, self.colors, self.fonts)
        
        # Center circle
        r_c = self.colors.COLOR_IDLE[0] + (self.colors.COLOR_HOVER[0] - self.colors.COLOR_IDLE[0]) * center_fade
        g_c = self.colors.COLOR_IDLE[1] + (self.colors.COLOR_HOVER[1] - self.colors.COLOR_IDLE[1]) * center_fade
        b_c = self.colors.COLOR_IDLE[2] + (self.colors.COLOR_HOVER[2] - self.colors.COLOR_IDLE[2]) * center_fade
        
        pygame.draw.circle(self.screen, (int(r_c), int(g_c), int(b_c)), ui_center, self.geometry.center_circle_radius)
        pygame.draw.circle(self.screen, self.colors.COLOR_OUTLINE, ui_center, self.geometry.center_circle_radius, 2)
        
        # Vẽ số trang nếu cần
        if app_state and app_state.show_page_indicator:
            self.draw_page_indicator(ui_center, app_state)
    
    def draw_page_indicator(self, ui_center, app_state):
        """Vẽ chỉ số trang ở giữa hình tròn"""
        page_text = f"{app_state.current_page + 1}/{app_state.total_pages}"
        
        # Tính toán thời gian hiển thị (0.5 giây)
        current_time = time.time()
        if current_time - app_state.page_indicator_time > 0.5:
            app_state.show_page_indicator = False
            return
        
        # Vẽ nền bán trong suốt
        indicator_radius = 20
        indicator_surface = pygame.Surface((indicator_radius * 2, indicator_radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(indicator_surface, (0, 0, 0, 180), 
                          (indicator_radius, indicator_radius), indicator_radius)
        self.screen.blit(indicator_surface, 
                        (ui_center[0] - indicator_radius, ui_center[1] - indicator_radius))
        
        # Vẽ text
        text_surf = self.fonts.font_small.render(page_text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=ui_center)
        self.screen.blit(text_surf, text_rect)
        
        # Vẽ viền
        pygame.draw.circle(self.screen, (255, 255, 255), ui_center, indicator_radius, 1)
    
    def draw_drop_zone(self, ui_center, editing_index, app_state=None):
        if editing_index is None:
            return

        dz_x = ui_center[0] - DROP_ZONE_WIDTH // 2
        dz_y = ui_center[1] + self.geometry.radius + 20
        
        rect = pygame.Rect(dz_x, dz_y, DROP_ZONE_WIDTH, DROP_ZONE_HEIGHT)
        
        pygame.draw.rect(self.screen, (70, 70, 70), rect, border_radius=10)
        pygame.draw.rect(self.screen, self.colors.COLOR_OUTLINE, rect, 2, border_radius=10)
        
        page_info = f"Page {app_state.current_page + 1}" if app_state else ""
        title = self.fonts.font_small.render(f"Sector {editing_index + 1} {page_info}", True, (255, 255, 255))
        msg1 = self.fonts.font_small.render("Drag & Drop", True, (200, 200, 200))
        msg2 = self.fonts.font_small.render("EXE, FILE or FOLDER here", True, (200, 200, 200))
        
        self.screen.blit(title, (rect.centerx - title.get_width()//2, rect.y + 10))
        self.screen.blit(msg1, (rect.centerx - msg1.get_width()//2, rect.y + 40))
        self.screen.blit(msg2, (rect.centerx - msg2.get_width()//2, rect.y + 65))
        
        return rect
    def draw_setting_ui(self, ui_center, radius, detected_modifiers, detected_key, 
                    custom_modifiers, custom_key, key_combination_detected):
        """Vẽ giao diện cài đặt Hotkey khi bấm Shift + ."""
        
        # Kích thước và vị trí của hộp setting
        box_width = 400
        box_height = 180
        box_x = ui_center[0] - box_width // 2
        box_y = ui_center[1] + radius + 30
        
        # Vẽ nền hộp
        box_rect = pygame.Rect(box_x, box_y, box_width, box_height)
        pygame.draw.rect(self.screen, (50, 50, 50), box_rect, border_radius=12)
        pygame.draw.rect(self.screen, self.colors.COLOR_OUTLINE, box_rect, 2, border_radius=12)
        
        # Tiêu đề
        title = self.fonts.font_normal.render("SET CUSTOM HOTKEY", True, (255, 255, 255))
        self.screen.blit(title, (box_x + (box_width - title.get_width()) // 2, box_y + 15))
        
        # Hiển thị phím đang được phát hiện
        from core.hotkey import HotkeyManager
        
        if key_combination_detected:
            detected_str = HotkeyManager.format_key_combination(detected_modifiers, detected_key)
            text_surf = self.fonts.font_normal.render(f"Detected: {detected_str}", True, (255, 255, 255))
        else:
            text_surf = self.fonts.font_normal.render("Press any key combination...", True, (200, 200, 200))
        
        self.screen.blit(text_surf, (box_x + (box_width - text_surf.get_width()) // 2, box_y + 55))
        
        # Hiển thị phím tắt hiện tại (nếu có)
        if custom_key or custom_modifiers:
            current_str = HotkeyManager.format_key_combination(custom_modifiers, custom_key)
            current_surf = self.fonts.font_small.render(f"Current: {current_str}", True, (180, 180, 180))
            self.screen.blit(current_surf, (box_x + (box_width - current_surf.get_width()) // 2, box_y + 85))
        
        # Hướng dẫn
        inst_y = box_y + 115
        inst1 = self.fonts.font_small.render("[ENTER] Confirm", True, (200, 200, 200))
        inst2 = self.fonts.font_small.render("[ESC] Cancel", True, (200, 200, 200))
        inst3 = self.fonts.font_small.render("[SHIFT + /] Reset to default", True, (200, 200, 200))
        
        self.screen.blit(inst1, (box_x + (box_width - inst1.get_width()) // 2, inst_y))
        self.screen.blit(inst2, (box_x + (box_width - inst2.get_width()) // 2, inst_y + 25))
        self.screen.blit(inst3, (box_x + (box_width - inst3.get_width()) // 2, inst_y + 50))    
    def draw_url_ui(self, center, local_index, url_manager, app_state):
        """Vẽ UI cho URL, local_index là index trong trang hiện tại (0-4)"""
        # QUAN TRỌNG: Chuyển đổi local index sang global index
        global_index = app_state.get_global_sector_index(local_index)
        url_info = url_manager.get_info(global_index)
        
        print(f"[DEBUG] URL UI - Page: {app_state.current_page + 1}, Local: {local_index}, Global: {global_index}")
        print(f"[DEBUG] URL Data: {url_info['url']}")
        
        ui_w, ui_h = 240, 160
        ui_x, ui_y = center[0] - ui_w // 2, center[1] - ui_h // 2
        
        # Nền Panel chính (Màu 70, 70, 70)
        ui_rect = pygame.Rect(ui_x, ui_y, ui_w, ui_h)
        pygame.draw.rect(self.screen, (70, 70, 70), ui_rect, border_radius=10)
        pygame.draw.rect(self.screen, (200, 200, 200), ui_rect, 1, border_radius=10)

        current_y = ui_y + 15
        
        # --- 1. Ô NHẬP TÊN ---
        input_rect = pygame.Rect(ui_x + 20, current_y, ui_w - 40, 30)
        # Nếu đang gõ thì viền trắng, không thì viền xám
        border_col = (255, 255, 255) if app_state.input_active else (100, 100, 100)
        pygame.draw.rect(self.screen, (40, 40, 40), input_rect, border_radius=5)
        pygame.draw.rect(self.screen, border_col, input_rect, 1, border_radius=5)
        
        # Hiển thị đúng tên từ dữ liệu của trang hiện tại
        display_name = app_state.input_text if app_state.input_active else (url_info["name"] or "SET NAME...")
        txt_name = self.fonts.font_normal.render(display_name, True, (255, 255, 255))
        self.screen.blit(txt_name, (input_rect.centerx - txt_name.get_width()//2, input_rect.centery - txt_name.get_height()//2))

        current_y += 45

        # --- 2. NÚT TRACKING (ON: TRẮNG | OFF: ĐEN) ---
        is_tracking = url_info["tracking"]
        track_rect = pygame.Rect(ui_x + 20, current_y, (ui_w - 50)//2, 30)
        
        bg_color = (255, 255, 255) if is_tracking else (0, 0, 0)
        txt_color = (0, 0, 0) if is_tracking else (255, 255, 255)
        
        pygame.draw.rect(self.screen, bg_color, track_rect, border_radius=5)
        label_track = "TRACK ON" if is_tracking else "TRACK OFF"
        txt_tr = self.fonts.font_small.render(label_track, True, txt_color)
        self.screen.blit(txt_tr, (track_rect.centerx - txt_tr.get_width()//2, track_rect.centery - txt_tr.get_height()//2))

        # --- 3. NÚT RENAME (THAY CHO DELETE) ---
        rename_rect = pygame.Rect(ui_x + ui_w//2 + 5, current_y, (ui_w - 50)//2, 30)
        pygame.draw.rect(self.screen, (50, 50, 50), rename_rect, border_radius=5)
        pygame.draw.rect(self.screen, (200, 200, 200), rename_rect, 1, border_radius=5)
        
        txt_rn = self.fonts.font_small.render("RENAME", True, (255, 255, 255))
        self.screen.blit(txt_rn, (rename_rect.centerx - txt_rn.get_width()//2, rename_rect.centery - txt_rn.get_height()//2))

        current_y += 45

        # --- 4. NÚT PASTE (FULL WIDTH DƯỚI CÙNG) ---
        paste_rect = pygame.Rect(ui_x + 20, current_y, ui_w - 40, 30)
        pygame.draw.rect(self.screen, (90, 90, 90), paste_rect, border_radius=5)
        
        url_txt = url_info["url"] if url_info["url"] else "PASTE URL"
        if len(url_txt) > 25: url_txt = url_txt[:22] + "..."
        txt_p = self.fonts.font_small.render(url_txt, True, (255, 255, 255))
        self.screen.blit(txt_p, (paste_rect.centerx - txt_p.get_width()//2, paste_rect.centery - txt_p.get_height()//2))

        return {
            "ui_rect": ui_rect,
            "name_input": input_rect,
            "tracking_btn": track_rect,
            "rename_btn": rename_rect,
            "paste_btn": paste_rect
        }