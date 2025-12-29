import math
import pygame
import os

class TrianglePart:
    def __init__(self, index, config):
        self.index = index
        self.current_offset = 0.0
        self.fade_factor = 0.0
        self.config = config
        
        # Icon data
        self.icon_surface = None
        self.exe_path = None
        
        # URL data - chỉ sử dụng URL.json
        self.url = None
        self.url_name = None
        self.url_tracking = False
        self.url_last_state = None  # Giữ để tương thích
        
    def load_data(self, icon_path, exe_path):
        # Reset trước khi load mới
        self.icon_surface = None
        self.exe_path = None
        
        self.exe_path = exe_path
        if icon_path and os.path.exists(icon_path):
            try:
                img = pygame.image.load(icon_path).convert_alpha()
                max_size = int(self.config.radius * 0.45)
                w, h = img.get_size()
                scale = min(max_size / w, max_size / h)
                new_size = (int(w * scale), int(h * scale))
                self.icon_surface = pygame.transform.smoothscale(img, new_size)
            except Exception as e:
                print(f"Error loading icon {icon_path}: {e}")
                self.icon_surface = None
        else:
            self.icon_surface = None

    def load_url_data(self, url, name, tracking, last_state):
        """Tải dữ liệu URL vào tam giác (chỉ từ URL.json)"""
        self.url = url
        self.url_name = name
        self.url_tracking = tracking
        self.url_last_state = last_state

    def reset_data(self):
        """Xóa dữ liệu exe và icon"""
        self.exe_path = None
        self.icon_surface = None

    def reset_url_data(self):
        """Xóa dữ liệu URL"""
        self.url = None
        self.url_name = None
        self.url_tracking = False
        self.url_last_state = None

    def reset_all(self):
        """Reset tất cả dữ liệu"""
        self.reset_data()
        self.reset_url_data()
        self.current_offset = 0.0
        self.fade_factor = 0.0

    def get_display_text(self):
        """Lấy text hiển thị (ưu tiên URL name, sau đó exe name)"""
        if self.url_name:
            display_text = self.url_name
        elif self.exe_path:
            if os.path.isdir(self.exe_path):
                # Lấy tên folder
                folder_name = os.path.basename(self.exe_path)
                if not folder_name:  # Nếu là root folder
                    folder_name = os.path.splitdrive(self.exe_path)[0] or "ROOT"
                display_text = folder_name
            else:
                filename = os.path.basename(self.exe_path)
                display_text = os.path.splitext(filename)[0]
        else:
            return ""
        
        # Giới hạn 5 ký tự
        if len(display_text) > 5:
            display_text = display_text[:5] + ".."
        return display_text

    def has_url(self):
        """Kiểm tra có URL không"""
        return self.url is not None and self.url != ""

    def has_exe(self):
        """Kiểm tra có EXE/FILE/FOLDER không"""
        return self.exe_path is not None and self.exe_path != ""

    def update(self, is_hovered, force_pop, is_setting, fade_speed):
        target_offset = 0.0
        if is_hovered: 
            target_offset = 15.0
        elif force_pop: 
            target_offset = 10.0
        elif is_setting and (self.index in [1, 2]): 
            target_offset = 30.0
            
        self.current_offset += (target_offset - self.current_offset) * 0.15
        
        if is_hovered: 
            self.fade_factor = min(1.0, self.fade_factor + fade_speed)
        else: 
            self.fade_factor = max(0.0, self.fade_factor - fade_speed)

    def draw(self, surface, center_pos, colors, fonts=None):
        # Chỉ vẽ nếu có dữ liệu hoặc đang trong trạng thái hover
            
        r = colors.COLOR_IDLE[0] + (colors.COLOR_HOVER[0] - colors.COLOR_IDLE[0]) * self.fade_factor
        g = colors.COLOR_IDLE[1] + (colors.COLOR_HOVER[1] - colors.COLOR_IDLE[1]) * self.fade_factor
        b = colors.COLOR_IDLE[2] + (colors.COLOR_HOVER[2] - colors.COLOR_IDLE[2]) * self.fade_factor
        
        angle_step = 2 * math.pi / self.config.num_sides
        start_angle = self.index * angle_step - math.pi/2
        end_angle = (self.index + 1) * angle_step - math.pi/2
        mid_angle = (start_angle + end_angle) / 2
        
        off_x = math.cos(mid_angle) * self.current_offset
        off_y = math.sin(mid_angle) * self.current_offset
        
        # Vẽ tam giác nền
        pts = [
            (center_pos[0] + off_x, center_pos[1] + off_y),
            (center_pos[0] + off_x + self.config.radius * math.cos(start_angle), 
             center_pos[1] + off_y + self.config.radius * math.sin(start_angle)),
            (center_pos[0] + off_x + self.config.radius * math.cos(end_angle), 
             center_pos[1] + off_y + self.config.radius * math.sin(end_angle))
        ]
        pygame.draw.polygon(surface, (int(r), int(g), int(b)), pts)
        pygame.draw.polygon(surface, colors.COLOR_OUTLINE, pts, 2)
        
        # --- XỬ LÝ VỊ TRÍ NỘI DUNG (ICON/TEXT/URL) ---
        icon_dist = self.config.radius * 0.65
        content_center_x = center_pos[0] + off_x + math.cos(mid_angle) * icon_dist
        content_center_y = center_pos[1] + off_y + math.sin(mid_angle) * icon_dist

        # Vẽ icon nếu có (cho EXE)
        if self.icon_surface:
            icon_rect = self.icon_surface.get_rect(center=(int(content_center_x), int(content_center_y)))
            surface.blit(self.icon_surface, icon_rect)
            
        # Vẽ text cho cả URL và EXE
        elif fonts and (self.has_url() or self.has_exe()):
            display_text = self.get_display_text()
            if display_text:
                text_surf = fonts.font_small.render(display_text, True, (255, 255, 255))
                
                # Tính góc xoay
                rotation_angle = -math.degrees(mid_angle) - 90
                
                rotated_text = pygame.transform.rotate(text_surf, rotation_angle)
                
                # Căn giữa text tại vị trí content_center
                text_rect = rotated_text.get_rect(center=(int(content_center_x), int(content_center_y)))
                
                # Vẽ bóng chữ
                shadow_surf = fonts.font_small.render(display_text, True, (0, 0, 0))
                rotated_shadow = pygame.transform.rotate(shadow_surf, rotation_angle)
                shadow_rect = rotated_shadow.get_rect(center=(int(content_center_x) + 1, int(content_center_y) + 1))
                
                surface.blit(rotated_shadow, shadow_rect)
                surface.blit(rotated_text, text_rect)

    def reset(self):
        self.current_offset = 0.0
        self.fade_factor = 0.0