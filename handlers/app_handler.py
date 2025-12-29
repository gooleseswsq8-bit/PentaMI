import math
import os
import pygame
import webbrowser
import pyperclip
import urllib.parse
import time
from config.constants import *
from core.window import WindowManager

def get_hovered_sector(mouse_pos, center, geometry):
    """Xác định index tam giác mà chuột đang trỏ vào (local index 0-4)"""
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

def handle_url_input_from_clipboard(app_state, url_manager, renderer):
    """Xử lý nhập URL từ clipboard"""
    try:
        idx = app_state.editing_index
        if idx is None:
            return False
            
        # Chuyển local index sang global index
        global_index = app_state.get_global_sector_index(idx)
        
        clipboard_text = pyperclip.paste().strip()
        
        if not (clipboard_text.startswith('http://') or clipboard_text.startswith('https://')):
            if '://' not in clipboard_text:
                clipboard_text = 'https://' + clipboard_text
        
        current_info = url_manager.get_info(global_index)
        new_name = current_info["name"]
        if not new_name:
            new_name = "LINK"

        url_manager.update_info(
            global_index, 
            url=clipboard_text,
            name=new_name,
            tracking=False,
            last_state=None
        )
        
        renderer.triangles[idx].load_url_data(
            clipboard_text,
            new_name,
            False,
            None
        )
        
        print(f"[SUCCESS] URL set for sector {idx+1} (page {app_state.current_page+1}): {clipboard_text[:80]}")
        return True
        
    except Exception as e:
        print(f"[ERROR] Error handling URL input: {e}")
        return False

def handle_url_deletion(app_state, url_manager, renderer):
    """Xử lý xóa URL"""
    try:
        idx = app_state.editing_index
        if idx is None:
            return False
        
        # Chuyển local index sang global index
        global_index = app_state.get_global_sector_index(idx)
        
        url_manager.delete_info(global_index)
        renderer.triangles[idx].reset_url_data()
        app_state.editing_index = None
        app_state.is_url_mode = False
        
        print(f"[DELETE] URL deleted for sector {idx+1} (page {app_state.current_page+1})")
        return True
        
    except Exception as e:
        print(f"[ERROR] Error deleting URL: {e}")
        return False

def toggle_url_tracking(app_state, url_manager, renderer, enable_tracking):
    """Bật/tắt chế độ tracking cho URL"""
    try:
        idx = app_state.editing_index
        if idx is None:
            return False
        
        # Chuyển local index sang global index
        global_index = app_state.get_global_sector_index(idx)
        
        url_info = url_manager.get_info(global_index)
        
        if enable_tracking:
            url_manager.update_info(global_index, tracking=True)
            print(f"[TRACK] Tracking ENABLED for sector {idx+1} (page {app_state.current_page+1})")
        else:
            url_manager.update_info(global_index, tracking=False)
            url_manager.update_info(global_index, last_state=None)
            print(f"[TRACK] Tracking DISABLED for sector {idx+1} (page {app_state.current_page+1})")
        
        url_info = url_manager.get_info(global_index)
        renderer.triangles[idx].load_url_data(
            url_info["url"],
            url_info["name"],
            url_info["tracking"],
            url_info["last_state"]
        )
        
        return True
        
    except Exception as e:
        print(f"[ERROR] Error toggling URL tracking: {e}")
        return False

def open_url_from_sector(app_state, url_manager, local_index, web_tracker=None):
    """Mở URL từ sector với cơ chế WebTracker"""
    try:
        # Chuyển local index sang global index
        global_index = app_state.get_global_sector_index(local_index)
        
        url_info = url_manager.get_info(global_index)
        url = url_info["url"]
        tracking = url_info["tracking"]
        last_state = url_info["last_state"]
        
        if not url:
            print(f"[ERROR] No URL found for sector {local_index+1} (page {app_state.current_page+1})")
            return False
        
        # LOGIC MỚI VỚI WEBTRACKER
        url_to_open = url  # Mặc định là URL gốc
        
        if tracking:
            # Tracking ON: Kiểm tra WebTracker có dữ liệu mới không
            if web_tracker:
                tracked_data = web_tracker.get_tracked_url(global_index)
                if tracked_data and tracked_data.get("is_tracking", False):
                    # Ưu tiên dùng URL từ WebTracker
                    if "last_session_data" in tracked_data and tracked_data["last_session_data"]:
                        url_to_open = tracked_data["last_session_data"].get("url", url)
                        print(f"[WEBTRACKER] Using tracked URL for sector {local_index+1} (page {app_state.current_page+1})")
                    else:
                        url_to_open = url
                        print(f"[WEBTRACKER] Using base URL (no session data)")
                else:
                    # Nếu có last_state từ URL.json
                    if last_state and isinstance(last_state, dict) and "url" in last_state:
                        url_to_open = last_state["url"]
                        print(f"[TRACKING] Using last_state URL for sector {local_index+1} (page {app_state.current_page+1})")
                    else:
                        url_to_open = url
                        print(f"[TRACKING] Using base URL (no last_state)")
            else:
                # Fallback: logic cũ nếu không có WebTracker
                if last_state and isinstance(last_state, dict) and "url" in last_state:
                    url_to_open = last_state["url"]
                    print(f"[TRACKING] Using last_state URL for sector {local_index+1} (page {app_state.current_page+1})")
                else:
                    url_to_open = url
                    print(f"[TRACKING] Using base URL (no last_state)")
        else:
            # Tracking OFF: Luôn mở URL gốc
            url_to_open = url
            print(f"[TRACKING_OFF] Tracking OFF: Opening base URL for sector {local_index+1} (page {app_state.current_page+1})")
        
        print(f"   URL: {url_to_open[:100]}")
        webbrowser.open(url_to_open)
        return True
        
    except Exception as e:
        print(f"[ERROR] Error opening URL for sector {local_index+1} (page {app_state.current_page+1}): {e}")
        return False

def handle_name_input_keypress(event, app_state, url_manager, renderer):
    """Xử lý gõ phím để đặt tên"""
    if not app_state.input_active or app_state.editing_index is None:
        return

    local_index = app_state.editing_index
    global_index = app_state.get_global_sector_index(local_index)
    
    if event.key == pygame.K_RETURN:
        new_name = app_state.input_text.strip()
        if not new_name: new_name = "LINK"
        
        url_manager.update_info(global_index, name=new_name)
        
        curr_info = url_manager.get_info(global_index)
        renderer.triangles[local_index].load_url_data(
            curr_info["url"], 
            new_name, 
            curr_info["tracking"], 
            curr_info["last_state"]
        )
        
        app_state.input_active = False 
        app_state.is_url_mode = False
        app_state.editing_index = None
        
        print(f"[SUCCESS] Name saved: '{new_name}' for sector {local_index+1} (page {app_state.current_page+1})")
        
    elif event.key == pygame.K_BACKSPACE:
        app_state.input_text = app_state.input_text[:-1]
        
    elif event.key == pygame.K_ESCAPE:
        app_state.input_active = False
        print("[ERROR] Name input cancelled")
        
    else:
        if len(app_state.input_text) < 6:
            app_state.input_text += event.unicode.upper()

def open_file_or_folder(path):
    """Mở file hoặc folder"""
    try:
        print(f"[OPEN] Attempting to open: {path}")
        
        if os.path.isdir(path):
            # Mở folder
            os.startfile(path)
            print(f"[OPEN] Opened folder: {path}")
        elif os.path.isfile(path):
            # Mở file với chương trình mặc định
            os.startfile(path)
            print(f"[OPEN] Opened file: {path}")
        else:
            print(f"[ERROR] Path not found: {path}")
            # Kiểm tra xem path có bị trích dẫn không
            if '"' in path or "'" in path:
                clean_path = path.strip('"').strip("'")
                print(f"[OPEN] Trying cleaned path: {clean_path}")
                if os.path.exists(clean_path):
                    os.startfile(clean_path)
                    return True
            return False
        return True
    except Exception as e:
        print(f"[ERROR] Error opening path {path}: {e}")
        return False

# Thêm các hàm mới cho page management
def handle_center_circle_click(app_state, mouse_pos, settings):
    """Xử lý click vào hình tròn giữa"""
    dx = mouse_pos[0] - settings.ui_center[0]
    dy = mouse_pos[1] - settings.ui_center[1]
    dist = math.hypot(dx, dy)
    
    if dist < 30:  # Radius của hình tròn giữa
        current_time = time.time()
        app_state.center_click_time = current_time
        app_state.center_click_pos = mouse_pos
        return True
    return False

def handle_mouse_wheel(event, app_state):
    """Xử lý lăn chuột để chuyển trang"""
    if event.y > 0:  # Lăn lên
        return app_state.prev_page()
    elif event.y < 0:  # Lăn xuống
        return app_state.next_page()
    return False