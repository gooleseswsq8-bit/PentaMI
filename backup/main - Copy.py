import pygame
import time
import math
import os
import webbrowser
import pyperclip
from config.constants import *
from config.settings import AppSettings, ExeManager, URLManager
from ui.themes import ColorTheme, FontTheme, Geometry
from ui.renderer import UIRenderer
from core.window import WindowManager
from core.hotkey import HotkeyManager
from core.state import AppState

# --- HÀM BỔ TRỢ (HELPER FUNCTIONS) ---

def get_hovered_sector(mouse_pos, center, geometry):
    """Xác định index tam giác mà chuột đang trỏ vào"""
    dx, dy = mouse_pos[0] - center[0], mouse_pos[1] - center[1]
    dist = math.hypot(dx, dy)
    
    if geometry.center_circle_radius <= dist < geometry.radius + 10:
        m_angle = (math.atan2(dy, dx) + math.pi/2) % (2 * math.pi)
        angle_step = 2 * math.pi / geometry.num_sides
        index = int(m_angle // angle_step)
        if 0 <= index < geometry.num_sides:
            return index
    return None

def toggle_launcher(app_state, settings, renderer):
    """Ẩn/Hiện Launcher và reset trạng thái"""
    was_visible = app_state.visible
    app_state.visible = not app_state.visible
    
    if app_state.visible and not was_visible:
        for tri in renderer.triangles:
            if hasattr(tri, 'reset'): 
                tri.reset()
        settings.ui_center = WindowManager.move_window_to_mouse(WIDTH, HEIGHT)
    else:
        # Reset các trạng thái chỉnh sửa khi ẩn
        app_state.editing_index = None
        app_state.is_url_mode = False
    
    app_state.record_toggle()

def handle_setting_toggle(app_state, settings, renderer):
    """Bật/Tắt chế độ cài đặt Hotkey hệ thống"""
    if settings.custom_key or settings.custom_modifiers:
        settings.reset_custom_hotkey()
        print("Reset to Default")
    else:
        was_visible = app_state.visible
        app_state.visible = True
        if not was_visible:
            for tri in renderer.triangles:
                if hasattr(tri, 'reset'): 
                    tri.reset()
        settings.ui_center = WindowManager.move_window_to_mouse(WIDTH, HEIGHT)
        app_state.is_setting_mode = True
        app_state.key_combination_detected = False
        app_state.detected_modifiers = set()
        app_state.detected_key = None
    
    app_state.record_toggle()

def handle_url_input_from_clipboard(app_state, url_manager, web_tracker, renderer):
    """Xử lý nhập URL từ clipboard"""
    try:
        idx = app_state.editing_index
        if idx is None:
            return False
            
        # Lấy URL từ clipboard
        clipboard_text = pyperclip.paste().strip()
        
        # Kiểm tra xem có phải URL hợp lệ không
        if not (clipboard_text.startswith('http://') or clipboard_text.startswith('https://')):
            # Thử thêm https:// nếu không có
            if '://' not in clipboard_text:
                clipboard_text = 'https://' + clipboard_text
        
        # Lấy thông tin website
        website_info = web_tracker.get_website_info(clipboard_text)
        
        # Cập nhật URL manager
        url_manager.update_info(
            idx, 
            url=clipboard_text,
            name=website_info["short_name"],
            tracking=False  # Mặc định là OFF
        )
        
        # Cập nhật triangle
        url_info = url_manager.get_info(idx)
        renderer.triangles[idx].load_url_data(
            url_info["url"],
            url_info["name"],
            url_info["tracking"],
            url_info["last_state"]
        )
        
        print(f"URL set for sector {idx}: {clipboard_text}")
        return True
        
    except Exception as e:
        print(f"Error handling URL input: {e}")
        return False

def handle_url_deletion(app_state, url_manager, renderer, web_tracker):
    """Xử lý xóa URL"""
    try:
        idx = app_state.editing_index
        if idx is None:
            return False
        
        # Dừng tracking nếu đang bật
        web_tracker.stop_tracking(idx)
        
        # Xóa URL từ manager
        url_manager.delete_info(idx)
        
        # Reset dữ liệu URL trong triangle
        renderer.triangles[idx].reset_url_data()
        
        # Đóng UI URL
        app_state.editing_index = None
        app_state.is_url_mode = False
        
        print(f"URL deleted for sector {idx}")
        return True
        
    except Exception as e:
        print(f"Error deleting URL: {e}")
        return False

def toggle_url_tracking(app_state, url_manager, web_tracker, renderer, enable_tracking):
    """Bật/tắt chế độ tracking cho URL"""
    try:
        idx = app_state.editing_index
        if idx is None:
            return False
        
        url_info = url_manager.get_info(idx)
        url = url_info["url"]
        
        if enable_tracking:
            # Bật tracking
            if url:
                web_tracker.start_tracking(idx, url)
                url_manager.update_info(idx, tracking=True)
                print(f"Tracking enabled for sector {idx}")
        else:
            # Tắt tracking
            web_tracker.stop_tracking(idx)
            url_manager.update_info(idx, tracking=False)
            print(f"Tracking disabled for sector {idx}")
        
        # Cập nhật triangle
        url_info = url_manager.get_info(idx)
        renderer.triangles[idx].load_url_data(
            url_info["url"],
            url_info["name"],
            url_info["tracking"],
            url_info["last_state"]
        )
        
        return True
        
    except Exception as e:
        print(f"Error toggling URL tracking: {e}")
        return False

def open_url_from_sector(app_state, url_manager, web_tracker, triangle_idx):
    """Mở URL từ sector với cơ chế tracking thông minh"""
    try:
        url_info = url_manager.get_info(triangle_idx)
        url = url_info["url"]
        tracking = url_info["tracking"]
        
        if not url:
            print(f"No URL found for sector {triangle_idx}")
            return False
        
        # Nếu tracking đang bật
        if tracking:
            # Lấy URL phiên cuối cùng từ web tracker
            last_session_url = web_tracker.get_last_session_url(triangle_idx)
            if last_session_url:
                webbrowser.open(last_session_url)
                print(f"Opened last session URL for sector {triangle_idx}: {last_session_url}")
            else:
                webbrowser.open(url)
                print(f"Opened URL for sector {triangle_idx}: {url}")
        else:
            # Mở URL gốc
            webbrowser.open(url)
            print(f"Opened URL for sector {triangle_idx}: {url}")
        
        return True
        
    except Exception as e:
        print(f"Error opening URL: {e}")
        return False

# --- CHƯƠNG TRÌNH CHÍNH ---

def main():
    pygame.init()
    
    # 1. Khởi tạo các thành phần quản lý
    settings = AppSettings()
    exe_manager = ExeManager()
    url_manager = URLManager()
    app_state = AppState()
    
    # 2. Khởi tạo cửa sổ Pygame
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.NOFRAME)
    hwnd = pygame.display.get_wm_info()["window"]
    WindowManager.set_transparent_window(hwnd)
    
    # 3. Khởi tạo UI/Themes
    colors = ColorTheme()
    fonts = FontTheme()
    geometry = Geometry(WIDTH, HEIGHT, NUM_SIDES)
    renderer = UIRenderer(screen, colors, fonts, geometry)
    
    # 4. Load dữ liệu từ exe.json và URL.json vào các tam giác
    renderer.init_triangles(NUM_SIDES, exe_manager)
    for i in range(NUM_SIDES):
        url_info = url_manager.get_info(i)
        # QUAN TRỌNG: Nếu tracking=true và có last_state, ưu tiên dùng last_state.url
        current_url = url_info["url"]
        if url_info["tracking"] and url_info["last_state"]:
            # Kiểm tra last_state có phải là dict không
            if isinstance(url_info["last_state"], dict) and "url" in url_info["last_state"]:
                current_url = url_info["last_state"]["url"]
            
        renderer.triangles[i].load_url_data(
                current_url,  # Dùng URL từ last_state nếu có
                url_info["name"],
                url_info["tracking"],
                url_info["last_state"]
            )
        print(f"Loaded URL for sector {i}: {current_url[:50] if current_url else 'None'} | Tracking: {url_info['tracking']}")    
    # Load URL data vào triangles
    for i in range(NUM_SIDES):
        url_info = url_manager.get_info(i)
        renderer.triangles[i].load_url_data(
            url_info["url"],
            url_info["name"],
            url_info["tracking"],
            url_info["last_state"]
        )
    
    clock = pygame.time.Clock()
    running = True
    mb4_was_pressed = False
    mb5_was_pressed = False
    
    # Biến cho URL UI
    url_ui_rect = None
    url_on_rect = None
    url_off_rect = None
    app_state.is_url_mode = False  # Chế độ URL (Shift + Chuột phải)
    
    # Biến để xác định key đang được giữ (tránh spam)
    keys_held = {}
    
    while running:
        current_time = time.time()
        
        # Xử lý sự kiện từ hệ điều hành
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # --- XỬ LÝ KÉO THẢ FILE (DRAG & DROP) ---
            if event.type == pygame.DROPFILE:
                if app_state.editing_index is not None:
                    file_path = event.file
                    ext = os.path.splitext(file_path)[1].lower()
                    idx = app_state.editing_index
                    
                    # Nếu đang ở chế độ URL, bỏ qua drag & drop
                    if app_state.is_url_mode:
                        continue
                    
                    if ext in ['.png', '.jpg', '.jpeg', '.ico', '.bmp']:
                        exe_manager.update_info(idx, icon_path=file_path)
                    elif ext in ['.exe', '.lnk']:
                        exe_manager.update_info(idx, exe_path=file_path)
                    
                    info = exe_manager.get_info(idx)
                    renderer.triangles[idx].load_data(info["icon_path"], info["exe_path"])
                    app_state.editing_index = None

            # --- XỬ LÝ PHÍM BẤM (KEYDOWN) ---
            if event.type == pygame.KEYDOWN:
                key = event.key
                modifiers = pygame.key.get_mods()
                
                # XÓA DỮ LIỆU BẰNG PHÍM BACKSPACE
                if app_state.editing_index is not None:
                    idx = app_state.editing_index
                    
                    # Nếu đang ở chế độ URL
                    if app_state.is_url_mode:
                        if key == pygame.K_BACKSPACE:
                            handle_url_deletion(app_state, url_manager, renderer)
                    
                    # Nếu đang ở chế độ EXE
                    elif key == pygame.K_BACKSPACE:
                        exe_manager.delete_info(idx)
                        renderer.triangles[idx].reset_data()
                        app_state.editing_index = None
                
                # Sao chép URL với Ctrl+C
                if key == pygame.K_c and modifiers & pygame.KMOD_CTRL:
                    if app_state.editing_index is not None and app_state.is_url_mode:
                        url_info = url_manager.get_info(app_state.editing_index)
                        if url_info["url"]:
                            pyperclip.copy(url_info["url"])
                            print(f"Copied URL to clipboard: {url_info['url']}")
                
                # Dán URL từ clipboard với Ctrl+V
                if key == pygame.K_v and modifiers & pygame.KMOD_CTRL:
                    if app_state.editing_index is not None and app_state.is_url_mode:
                        handle_url_input_from_clipboard(app_state, url_manager, renderer)
                
                # Logic cho Setting Mode (Hotkey)
                if app_state.is_setting_mode:
                    if key == pygame.K_RETURN:
                        if app_state.detected_key or app_state.detected_modifiers:
                            settings.custom_modifiers = app_state.detected_modifiers.copy()
                            settings.custom_key = app_state.detected_key
                            settings.save_to_json()
                        app_state.is_setting_mode = False
                        app_state.key_combination_detected = False
                        app_state.detected_modifiers = set()
                        app_state.detected_key = None
                    elif key == pygame.K_ESCAPE:
                        app_state.is_setting_mode = False
                        app_state.key_combination_detected = False
                        app_state.detected_modifiers = set()
                        app_state.detected_key = None
                
                # Lưu key đang được nhấn
                keys_held[key] = current_time
            
            # --- XỬ LÝ KEY UP ---
            if event.type == pygame.KEYUP:
                if event.key in keys_held:
                    del keys_held[event.key]
            
            # --- XỬ LÝ CHUỘT (CLICK) ---
            if event.type == pygame.MOUSEBUTTONDOWN and app_state.visible and not app_state.is_setting_mode:
                mouse_pos = pygame.mouse.get_pos()
                hovered_idx = get_hovered_sector(mouse_pos, settings.ui_center, geometry)
                modifiers = pygame.key.get_mods()
                
                # Chuột TRÁI: Chạy app hoặc mở URL hoặc click UI
                if event.button == 1:
                    # Kiểm tra click trên nút ON/OFF URL
                    if app_state.is_url_mode and url_on_rect and url_off_rect:
                        clicked_on = False
                        if url_on_rect.collidepoint(mouse_pos):
                            toggle_url_tracking(app_state, url_manager, renderer, True)
                            clicked_on = True
                        elif url_off_rect.collidepoint(mouse_pos):
                            toggle_url_tracking(app_state, url_manager, renderer, False)
                            clicked_on = True
                        
                        # LOGIC MỚI: Tự động tắt khung sau khi bấm chọn
                        if clicked_on:
                            app_state.editing_index = None
                            app_state.is_url_mode = False
                    
                    # Click vào tam giác
                    elif hovered_idx is not None:
                        # Kiểm tra có URL không
                        if renderer.triangles[hovered_idx].has_url():
                            # Mở URL với cơ chế tracking thông minh
                            open_url_from_sector(app_state, url_manager,  hovered_idx)
                            toggle_launcher(app_state, settings, renderer)
                        
                        # Kiểm tra có EXE không
                        elif renderer.triangles[hovered_idx].exe_path and os.path.exists(renderer.triangles[hovered_idx].exe_path):
                            try:
                                os.startfile(renderer.triangles[hovered_idx].exe_path)
                                toggle_launcher(app_state, settings, renderer)
                            except Exception as e:
                                print(f"Error: {e}")
                    
                    # Click ra ngoài - đóng UI
                    else:
                        app_state.editing_index = None
                        app_state.is_url_mode = False
                
                # Chuột PHẢI: Mở vùng chỉnh sửa
                elif event.button == 3:
                    if hovered_idx is not None:
                        # Shift + Chuột phải: Mở URL UI
                        if modifiers & pygame.KMOD_SHIFT:
                            # Nếu đang mở UI URL cho cùng sector, đóng lại
                            if app_state.editing_index == hovered_idx and app_state.is_url_mode:
                                app_state.editing_index = None
                                app_state.is_url_mode = False
                            # Nếu đang mở UI EXE cho cùng sector, chuyển sang URL
                            elif app_state.editing_index == hovered_idx and not app_state.is_url_mode:
                                app_state.is_url_mode = True
                            # Mở UI URL mới
                            else:
                                app_state.editing_index = hovered_idx
                                app_state.is_url_mode = True
                        
                        # Chuột phải thường: Mở Drop Zone EXE
                        else:
                            # Nếu đang mở UI EXE cho cùng sector, đóng lại
                            if app_state.editing_index == hovered_idx and not app_state.is_url_mode:
                                app_state.editing_index = None
                            # Nếu đang mở UI URL cho cùng sector, chuyển sang EXE
                            elif app_state.editing_index == hovered_idx and app_state.is_url_mode:
                                app_state.is_url_mode = False
                            # Mở UI EXE mới
                            else:
                                app_state.editing_index = hovered_idx
                                app_state.is_url_mode = False

        # --- LOGIC HOTKEY HỆ THỐNG ---
        shift_down = (HotkeyManager.is_key_pressed(VK_SHIFT) or 
                     HotkeyManager.is_key_pressed(VK_LSHIFT) or 
                     HotkeyManager.is_key_pressed(VK_RSHIFT))
        ctrl_down = (HotkeyManager.is_key_pressed(VK_CONTROL) or 
                    HotkeyManager.is_key_pressed(VK_LCONTROL) or 
                    HotkeyManager.is_key_pressed(VK_RCONTROL))
        alt_down = (HotkeyManager.is_key_pressed(VK_MENU) or 
                   HotkeyManager.is_key_pressed(VK_LMENU) or 
                   HotkeyManager.is_key_pressed(VK_RMENU))
        
        if app_state.can_toggle():
            # Default Hotkey: Shift + / để ẩn/hiện
            if shift_down and HotkeyManager.is_key_pressed(VK_SLASH):
                if not (settings.custom_key or settings.custom_modifiers):
                    toggle_launcher(app_state, settings, renderer)
            
            # NEW: Shift + . để mở giao diện setting hotkey
            if shift_down and HotkeyManager.is_key_pressed(VK_PERIOD):
                handle_setting_toggle(app_state, settings, renderer)
            
            # Custom Hotkey để ẩn/hiện
            elif (settings.custom_key or settings.custom_modifiers) and \
                 HotkeyManager.is_combination_pressed(settings.custom_modifiers, settings.custom_key):
                if not app_state.is_setting_mode:
                    toggle_launcher(app_state, settings, renderer)

            # Nút chuột phụ (MB4/MB5)
            mb4_pressed = HotkeyManager.is_key_pressed(VK_XBUTTON1)
            mb5_pressed = HotkeyManager.is_key_pressed(VK_XBUTTON2)
            any_mod = shift_down or ctrl_down or alt_down
            
            if any_mod:
                if (mb4_pressed and not mb4_was_pressed) or (mb5_pressed and not mb5_was_pressed):
                    toggle_launcher(app_state, settings, renderer)
            
            mb4_was_pressed = mb4_pressed
            mb5_was_pressed = mb5_pressed

        # Update trạng thái Setting Mode
        if app_state.is_setting_mode:
            detected_modifiers, detected_key = HotkeyManager.detect_key_combination()
            if detected_key or detected_modifiers:
                app_state.detected_modifiers = detected_modifiers
                app_state.detected_key = detected_key
                app_state.key_combination_detected = True

        # --- VẼ GIAO DIỆN ---
        screen.fill(CHROMA_KEY)
        
        if app_state.visible:
            mouse_pos = pygame.mouse.get_pos()
            if settings.ui_center == (0, 0): 
                settings.ui_center = geometry.center
            
            dx, dy = mouse_pos[0] - settings.ui_center[0], mouse_pos[1] - settings.ui_center[1]
            app_state.update_center_fade(math.hypot(dx, dy) < geometry.center_circle_radius, FADE_SPEED)
            
            # 1. Vẽ các tam giác & Icon/Text
            renderer.draw_main_ui(mouse_pos, settings.ui_center, app_state.center_fade, app_state.is_setting_mode)
            
            # 2. Vẽ vùng Drop Zone nếu đang chỉnh sửa EXE
            if app_state.editing_index is not None and not app_state.is_url_mode:
                renderer.draw_drop_zone(settings.ui_center, app_state.editing_index)
            
            # 3. Vẽ URL UI nếu đang trong chế độ URL
            elif app_state.editing_index is not None and app_state.is_url_mode:
                url_ui_rect, url_on_rect, url_off_rect = renderer.draw_url_ui(
                    settings.ui_center, 
                    app_state.editing_index,
                    url_manager
                )
            
            # 4. Vẽ Setting UI nếu đang trong chế độ cài đặt
            if app_state.is_setting_mode:
                renderer.draw_setting_ui(
                    settings.ui_center, 
                    geometry.radius, 
                    app_state.detected_modifiers, 
                    app_state.detected_key,
                    settings.custom_modifiers, 
                    settings.custom_key, 
                    app_state.key_combination_detected
                )
        
        pygame.display.flip()
        
        

    pygame.quit()

if __name__ == "__main__":
    main()