import pygame
import math
import ctypes
import time

# --- Windows API Constants ---
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x80000
WS_EX_TOPMOST = 0x00000008
LWA_COLORKEY = 1

# Virtual Key Codes
VK_SHIFT   = 0x10
VK_CONTROL = 0x11
VK_MENU    = 0x12  # Alt
VK_LSHIFT = 0xA0
VK_RSHIFT = 0xA1
VK_LCONTROL = 0xA2
VK_RCONTROL = 0xA3
VK_LMENU = 0xA4
VK_RMENU = 0xA5
VK_SLASH  = 0xBF  # /
VK_PERIOD = 0xBE  # .
VK_RETURN = 0x0D
VK_ESCAPE = 0x1B
VK_SPACE  = 0x20
VK_TAB    = 0x09
def set_transparent_window():
    hwnd = pygame.display.get_wm_info()["window"]
    style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
    ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_LAYERED | WS_EX_TOPMOST)
    chroma_key = 255 + (0 << 8) + (255 << 16) # Magenta
    ctypes.windll.user32.SetLayeredWindowAttributes(hwnd, chroma_key, 0, LWA_COLORKEY)

def is_key_pressed(vk_code):
    """Kiểm tra trạng thái vật lý của phím"""
    if vk_code is None: return False
    return ctypes.windll.user32.GetAsyncKeyState(vk_code) & 0x8000

pygame.init()
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.NOFRAME)
set_transparent_window()

# --- CẤU HÌNH MÀU SẮC (Đã chỉnh toàn bộ text thành trắng) ---
COLOR_IDLE = (70, 70, 70)
COLOR_HOVER = (180, 180, 180)
COLOR_OUTLINE = (0, 0, 0)
CHROMA_KEY = (255, 0, 255)
COLOR_BOX = (40, 40, 40)       # Màu nền hộp tối hơn chút cho sang

# Tất cả text đều là màu trắng theo yêu cầu
COLOR_TEXT_WHITE = (255, 255, 255) 

# Biến vị trí UI
UI_CENTER = (WIDTH // 2, HEIGHT // 2)
RADIUS = int(100 * 5 / 7)
CENTER_CIRCLE_RADIUS = int(35 * 5 / 7) 
NUM_SIDES = 5
FADE_SPEED = 1.0 / (0.4 * 60)

# Khởi tạo font
pygame.font.init()
font = pygame.font.SysFont('Arial', 20)
font_small = pygame.font.SysFont('Arial', 16)
font_large = pygame.font.SysFont('Arial', 24, bold=True)

class TrianglePart:
    def __init__(self, index):
        self.index = index
        self.current_offset = 0.0
        self.fade_factor = 0.0
        # Center sẽ được cập nhật liên tục theo UI_CENTER
        
    def update(self, is_hovered, force_pop, is_setting):
        target_offset = 0.0
        if is_hovered: 
            target_offset = 15.0
        elif force_pop: 
            target_offset = 10.0
        elif is_setting and (self.index in [1, 2]): 
            target_offset = 30.0
            
        self.current_offset += (target_offset - self.current_offset) * 0.15
        
        if is_hovered: self.fade_factor = min(1.0, self.fade_factor + FADE_SPEED)
        else: self.fade_factor = max(0.0, self.fade_factor - FADE_SPEED)

    def draw(self, surface, center_pos):
        r = COLOR_IDLE[0] + (COLOR_HOVER[0] - COLOR_IDLE[0]) * self.fade_factor
        g = COLOR_IDLE[1] + (COLOR_HOVER[1] - COLOR_IDLE[1]) * self.fade_factor
        b = COLOR_IDLE[2] + (COLOR_HOVER[2] - COLOR_IDLE[2]) * self.fade_factor
        
        angle_step = 2 * math.pi / NUM_SIDES
        start_angle = self.index * angle_step - math.pi/2
        end_angle = (self.index + 1) * angle_step - math.pi/2
        mid_angle = (start_angle + end_angle) / 2
        off_x, off_y = math.cos(mid_angle) * self.current_offset, math.sin(mid_angle) * self.current_offset
        
        # Vẽ dựa trên center_pos động (để bám theo chuột chính xác)
        pts = [(center_pos[0] + off_x, center_pos[1] + off_y),
               (center_pos[0] + off_x + RADIUS * math.cos(start_angle), center_pos[1] + off_y + RADIUS * math.sin(start_angle)),
               (center_pos[0] + off_x + RADIUS * math.cos(end_angle), center_pos[1] + off_y + RADIUS * math.sin(end_angle))]
        pygame.draw.polygon(surface, (int(r), int(g), int(b)), pts)
        pygame.draw.polygon(surface, COLOR_OUTLINE, pts, 2)

triangles = [TrianglePart(i) for i in range(NUM_SIDES)]

# State variables
visible = True
is_setting_mode = False
custom_modifiers = set()
custom_key = None
center_fade = 0.0
last_toggle_time = 0

# Setting detection
key_combination_detected = False
detected_modifiers = set()
detected_key = None

clock = pygame.time.Clock()
running = True

def get_key_name(vk_code):
    if vk_code == VK_RETURN: return "ENTER"
    if vk_code == VK_ESCAPE: return "ESC"
    if vk_code == VK_LSHIFT or vk_code == VK_RSHIFT or vk_code == VK_SHIFT: return "SHIFT"
    if vk_code == VK_LCONTROL or vk_code == VK_RCONTROL or vk_code == VK_CONTROL: return "CTRL"
    if vk_code == VK_LMENU or vk_code == VK_RMENU or vk_code == VK_MENU: return "ALT"
    
    scan_code = ctypes.windll.user32.MapVirtualKeyW(vk_code, 0)
    if scan_code:
        buf = ctypes.create_unicode_buffer(32)
        if ctypes.windll.user32.GetKeyNameTextW(scan_code << 16, buf, 32):
            return buf.value.upper()
    return f"KEY {vk_code}"

def move_window_to_mouse():
    """
    Di chuyển cửa sổ đến vị trí chuột.
    Cập nhật UI_CENTER để tâm vòng tròn LUÔN trùng với con trỏ chuột,
    kể cả khi cửa sổ bị chặn bởi mép màn hình.
    """
    global UI_CENTER
    try:
        cursor_pos = ctypes.wintypes.POINT()
        ctypes.windll.user32.GetCursorPos(ctypes.byref(cursor_pos))
        mouse_x, mouse_y = cursor_pos.x, cursor_pos.y
        
        screen_width = ctypes.windll.user32.GetSystemMetrics(0)
        screen_height = ctypes.windll.user32.GetSystemMetrics(1)
        
        # Vị trí lý tưởng của cửa sổ (mouse nằm giữa)
        target_win_x = mouse_x - WIDTH // 2
        target_win_y = mouse_y - HEIGHT // 2
        
        # Kẹp vị trí cửa sổ vào trong màn hình
        actual_win_x = max(0, min(target_win_x, screen_width - WIDTH))
        actual_win_y = max(0, min(target_win_y, screen_height - HEIGHT))
        
        hwnd = pygame.display.get_wm_info()["window"]
        ctypes.windll.user32.SetWindowPos(hwnd, 0, actual_win_x, actual_win_y, 0, 0, 0x0001)
        
        # Tính toán lại tâm UI bên trong cửa sổ pygame
        # Nếu cửa sổ bị dịch chuyển do mép màn hình, tâm UI phải dịch ngược lại để bám chuột
        rel_x = mouse_x - actual_win_x
        rel_y = mouse_y - actual_win_y
        
        UI_CENTER = (rel_x, rel_y)
        return True
    except Exception as e:
        print(f"Error moving window: {e}")
        return False

def format_key_combination(modifiers, key):
    mod_str = []
    # Gom nhóm Shift/Ctrl/Alt để hiển thị đẹp
    has_shift = any(m in [VK_LSHIFT, VK_RSHIFT, VK_SHIFT] for m in modifiers)
    has_ctrl = any(m in [VK_LCONTROL, VK_RCONTROL, VK_CONTROL] for m in modifiers)
    has_alt = any(m in [VK_LMENU, VK_RMENU, VK_MENU] for m in modifiers)
    
    if has_ctrl: mod_str.append("Ctrl")
    if has_shift: mod_str.append("Shift")
    if has_alt: mod_str.append("Alt")
    
    k_str = get_key_name(key) if key else ""
    
    if mod_str:
        return " + ".join(mod_str) + (" + " + k_str if k_str else "")
    return k_str

def is_combination_pressed(saved_modifiers, saved_key):
    """
    Logic kiểm tra phím thông minh hơn:
    - Không phân biệt trái/phải (Left Shift cũng tính là Shift).
    - Chỉ cần modifier được nhấn là tính, bất kể user dùng bên nào.
    """
    if not saved_key and not saved_modifiers: return False

    # 1. Kiểm tra phím chính
    if saved_key:
        if not is_key_pressed(saved_key): return False
    
    # 2. Kiểm tra Modifiers (Shift/Ctrl/Alt)
    # Xác định user cần nhấn những loại nào
    need_shift = any(m in [VK_LSHIFT, VK_RSHIFT, VK_SHIFT] for m in saved_modifiers)
    need_ctrl = any(m in [VK_LCONTROL, VK_RCONTROL, VK_CONTROL] for m in saved_modifiers)
    need_alt = any(m in [VK_LMENU, VK_RMENU, VK_MENU] for m in saved_modifiers)
    
    # Kiểm tra thực tế
    is_shift_down = is_key_pressed(VK_SHIFT) or is_key_pressed(VK_LSHIFT) or is_key_pressed(VK_RSHIFT)
    is_ctrl_down = is_key_pressed(VK_CONTROL) or is_key_pressed(VK_LCONTROL) or is_key_pressed(VK_RCONTROL)
    is_alt_down = is_key_pressed(VK_MENU) or is_key_pressed(VK_LMENU) or is_key_pressed(VK_RMENU)
    
    if need_shift and not is_shift_down: return False
    if need_ctrl and not is_ctrl_down: return False
    if need_alt and not is_alt_down: return False
    
    # Logic "Strict": Đảm bảo không nhấn thừa modifier mà user không cài
    # Ví dụ: Cài Shift+S, nhưng ấn Ctrl+Shift+S -> Phải return False
    if not need_shift and is_shift_down: return False
    if not need_ctrl and is_ctrl_down: return False
    if not need_alt and is_alt_down: return False
    
    # Đảm bảo không có phím ký tự nào khác đang được nhấn (tránh nhiễu)
    # Phần này có thể bỏ qua để tối ưu hiệu năng, nhưng giữ lại nếu muốn strict mode
    
    return True

def detect_key_combination():
    """Phát hiện tổ hợp phím và chuẩn hóa về dạng chung"""
    global detected_modifiers, detected_key, key_combination_detected
    
    current_mods = set()
    if is_key_pressed(VK_SHIFT) or is_key_pressed(VK_LSHIFT) or is_key_pressed(VK_RSHIFT):
        current_mods.add(VK_SHIFT) # Lưu dạng chung
    if is_key_pressed(VK_CONTROL) or is_key_pressed(VK_LCONTROL) or is_key_pressed(VK_RCONTROL):
        current_mods.add(VK_CONTROL)
    if is_key_pressed(VK_MENU) or is_key_pressed(VK_LMENU) or is_key_pressed(VK_RMENU):
        current_mods.add(VK_MENU)
        
    found_key = None
    # Quét các phím thường (0x30-0x5A: 0-9, A-Z) và F-keys
    check_ranges = list(range(0x30, 0x5B)) + list(range(0x70, 0x88)) + [VK_SPACE, VK_TAB, VK_SLASH, VK_PERIOD, 0xC0] # 0xC0 is `~
    
    for vk in check_ranges:
        if is_key_pressed(vk):
            found_key = vk
            break
            
    if found_key or current_mods:
        # Chỉ cập nhật nếu có sự thay đổi hoặc có phím mới
        if found_key != detected_key or current_mods != detected_modifiers:
            detected_modifiers = current_mods
            detected_key = found_key
            key_combination_detected = True
        return True
    return False

# --- MAIN LOOP ---
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
        
        if is_setting_mode and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if detected_key or detected_modifiers:
                    custom_modifiers = detected_modifiers.copy()
                    custom_key = detected_key
                    print(f"Set: {format_key_combination(custom_modifiers, custom_key)}")
                is_setting_mode = False
                key_combination_detected = False
                detected_modifiers = set()
                detected_key = None
                
            elif event.key == pygame.K_ESCAPE:
                is_setting_mode = False
                key_combination_detected = False
                detected_modifiers = set()
                detected_key = None

    # Logic phím tắt Global
    now = time.time()
    if now - last_toggle_time > 0.25:
        shift_down = is_key_pressed(VK_SHIFT) or is_key_pressed(VK_LSHIFT) or is_key_pressed(VK_RSHIFT)
        
        # 1. Default: Shift + /
        if shift_down and is_key_pressed(VK_SLASH):
            if not (custom_key or custom_modifiers):
                visible = not visible
                if visible: move_window_to_mouse()
                last_toggle_time = now

        # 2. Config: Shift + .
        elif shift_down and is_key_pressed(VK_PERIOD):
            if custom_key or custom_modifiers:
                custom_modifiers.clear()
                custom_key = None
                print("Reset to Default")
            else:
                visible = True
                move_window_to_mouse()
                is_setting_mode = True
                key_combination_detected = False
            last_toggle_time = now

        # 3. Custom Key
        elif (custom_key or custom_modifiers) and is_combination_pressed(custom_modifiers, custom_key):
            if not is_setting_mode:
                visible = not visible
                if visible: move_window_to_mouse()
                last_toggle_time = now

    if is_setting_mode:
        detect_key_combination()

    # Drawing
    screen.fill(CHROMA_KEY)
    
    if visible:
        mouse_pos = pygame.mouse.get_pos()
        # Tính khoảng cách dựa trên UI_CENTER động
        dx, dy = mouse_pos[0] - UI_CENTER[0], mouse_pos[1] - UI_CENTER[1]
        dist = math.hypot(dx, dy)
        
        is_center_hovered = dist < CENTER_CIRCLE_RADIUS
        center_fade = min(1.0, center_fade + FADE_SPEED) if is_center_hovered else max(0.0, center_fade - FADE_SPEED)

        m_angle = (math.atan2(dy, dx) + math.pi/2) % (2 * math.pi)
        
        for i, tri in enumerate(triangles):
            is_tri_hovered = (CENTER_CIRCLE_RADIUS <= dist < RADIUS + 10) and \
                             (i * (2*math.pi/5) <= m_angle < (i+1) * (2*math.pi/5))
            tri.update(is_tri_hovered, is_center_hovered, is_setting_mode)
            # Truyền UI_CENTER vào hàm draw để tam giác luôn bám theo tâm
            tri.draw(screen, UI_CENTER)

        # Draw Center Circle
        r_c = COLOR_IDLE[0] + (COLOR_HOVER[0] - COLOR_IDLE[0]) * center_fade
        g_c = COLOR_IDLE[1] + (COLOR_HOVER[1] - COLOR_IDLE[1]) * center_fade
        b_c = COLOR_IDLE[2] + (COLOR_HOVER[2] - COLOR_IDLE[2]) * center_fade
        pygame.draw.circle(screen, (int(r_c), int(g_c), int(b_c)), UI_CENTER, CENTER_CIRCLE_RADIUS)
        pygame.draw.circle(screen, COLOR_OUTLINE, UI_CENTER, CENTER_CIRCLE_RADIUS, 2)

        # Draw Setting UI
        if is_setting_mode:
            # Tăng chiều cao hộp để chứa hết chữ (Fix lỗi nhem màu văn bản)
            box_width = 400
            box_height = 180  # Tăng từ 140 lên 180
            box_x = UI_CENTER[0] - box_width // 2
            box_y = UI_CENTER[1] + RADIUS + 30 
            
            box_rect = pygame.Rect(box_x, box_y, box_width, box_height)
            
            # Vẽ nền hộp đặc để chữ hiển thị rõ
            pygame.draw.rect(screen, COLOR_BOX, box_rect, border_radius=12)
            pygame.draw.rect(screen, COLOR_OUTLINE, box_rect, 2, border_radius=12)
            
            # Title
            title_surf = font_large.render("SET CUSTOM HOTKEY", True, COLOR_TEXT_WHITE)
            screen.blit(title_surf, (box_x + (box_width - title_surf.get_width()) // 2, box_y + 15))
            
            # Detected Key
            if key_combination_detected:
                txt = f"Detected: {format_key_combination(detected_modifiers, detected_key)}"
                surf = font.render(txt, True, COLOR_TEXT_WHITE)
            else:
                surf = font.render("Press any key combination...", True, COLOR_TEXT_WHITE)
            screen.blit(surf, (box_x + (box_width - surf.get_width()) // 2, box_y + 55))
            
            # Current Key
            if custom_key or custom_modifiers:
                curr = format_key_combination(custom_modifiers, custom_key)
                surf_c = font_small.render(f"Current: {curr}", True, COLOR_TEXT_WHITE)
                screen.blit(surf_c, (box_x + (box_width - surf_c.get_width()) // 2, box_y + 85))
            
            # Instructions (Vẽ BÊN TRONG hộp để không bị lỗi viền chữ)
            inst_y_start = box_y + 115
            inst1 = font_small.render("[ENTER] Confirm", True, COLOR_TEXT_WHITE)
            inst2 = font_small.render("[ESC] Cancel", True, COLOR_TEXT_WHITE)
            
            screen.blit(inst1, (box_x + (box_width - inst1.get_width()) // 2, inst_y_start))
            screen.blit(inst2, (box_x + (box_width - inst2.get_width()) // 2, inst_y_start + 25))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()