import pygame
import os
import pyperclip
import math
from handlers.app_handler import (
    get_hovered_sector, toggle_url_tracking, 
    open_url_from_sector, toggle_launcher,
    handle_url_input_from_clipboard, handle_url_deletion,
    handle_center_circle_click, handle_mouse_wheel,
    open_file_or_folder
)

def handle_events(event, app_state, settings, exe_manager, url_manager, 
                  renderer, geometry, keys_held, current_time, ui_elements):
    """Xử lý tất cả sự kiện PyGame"""
    
    result = {
        'running': True,
        'keys_held': keys_held,
        'ui_elements': ui_elements
    }
    
    if event.type == pygame.QUIT:
        result['running'] = False
        return result
    
    # --- XỬ LÝ MOUSEWHEEL (CHUYỂN TRANG) ---
    elif event.type == pygame.MOUSEWHEEL:
        # Kiểm tra nếu chuột đang ở trong hình tròn giữa
        mouse_pos = pygame.mouse.get_pos()
        dx = mouse_pos[0] - settings.ui_center[0]
        dy = mouse_pos[1] - settings.ui_center[1]
        dist = math.hypot(dx, dy)
        
        if dist < geometry.center_circle_radius:
            handle_mouse_wheel(event, app_state)
            return result
    
    # --- XỬ LÝ KÉO THẢ FILE ---
    if event.type == pygame.DROPFILE:
        _handle_drop_file(event, app_state, exe_manager, renderer)
    
    # --- XỬ LÝ PHÍM BẤM ---
    elif event.type == pygame.KEYDOWN:
        result['keys_held'] = _handle_keydown(
            event, app_state, settings, exe_manager, 
            url_manager, renderer, keys_held, current_time
        )
    
    # --- XỬ LÝ KEY UP ---
    elif event.type == pygame.KEYUP:
        result['keys_held'] = _handle_keyup(event, keys_held)
    
    # --- XỬ LÝ CHUỘT ---
    elif event.type == pygame.MOUSEBUTTONDOWN:
        result['ui_elements'] = _handle_mouse_button_down(
            event, app_state, settings, url_manager, 
            renderer, geometry, ui_elements
        )
    
    return result


def _handle_drop_file(event, app_state, exe_manager, renderer):
    """Xử lý kéo thả file"""
    if app_state.editing_index is None or app_state.is_url_mode:
        return
    
    file_path = event.file
    print(f"[DROP] File dropped: {file_path}")  # Debug
    ext = os.path.splitext(file_path)[1].lower() if os.path.isfile(file_path) else ''
    idx = app_state.editing_index
    
    # Chuyển local index sang global index
    global_index = app_state.get_global_sector_index(idx)
    
    print(f"[DROP] Processing drop for sector {idx+1} (global: {global_index})")
    
    # Kiểm tra nếu là folder
    if os.path.isdir(file_path):
        print(f"[DROP] Detected as folder: {file_path}")
        # Gán trực tiếp vào triangle (bypass exe_manager nếu cần)
        renderer.triangles[idx].load_data(None, file_path)
        
        # Lưu vào exe_manager
        success = exe_manager.update_info(global_index, exe_path=file_path)
        if success:
            print(f"[DROP] Folder assigned successfully: {file_path}")
            app_state.editing_index = None
        else:
            print(f"[DROP] Failed to assign folder via exe_manager")
            # Vẫn giữ trong triangle mặc dù exe_manager có lỗi
    elif ext in ['.png', '.jpg', '.jpeg', '.ico', '.bmp']:
        print(f"[DROP] Detected as image: {file_path}")
        exe_manager.update_info(global_index, icon_path=file_path)
        info = exe_manager.get_info(global_index)
        renderer.triangles[idx].load_data(info["icon_path"], info["exe_path"])
        app_state.editing_index = None
    elif ext in ['.exe', '.lnk', '.bat', '.cmd', '.ps1', 
                 '.txt', '.doc', '.docx', '.pdf', '.jpg', 
                 '.png', '.mp3', '.mp4', '.zip', '.rar']:
        print(f"[DROP] Detected as supported file: {file_path}")
        if exe_manager.update_info(global_index, exe_path=file_path):
            info = exe_manager.get_info(global_index)
            renderer.triangles[idx].load_data(info["icon_path"], info["exe_path"])
            app_state.editing_index = None
            print(f"[DROP] File assigned: {file_path}")
        else:
            print(f"[DROP] Failed to assign file")
    else:
        print(f"[DROP] Unsupported file type or folder: {file_path}")
        # Thử xem nếu là folder không được phát hiện
        try:
            # Kiểm tra lại nếu là folder
            if os.path.isdir(file_path):
                print(f"[DROP] Retry: Detected as folder on second check")
                renderer.triangles[idx].load_data(None, file_path)
                exe_manager.update_info(global_index, exe_path=file_path)
                app_state.editing_index = None
        except Exception as e:
            print(f"[DROP] Error in folder processing: {e}")


def _handle_keydown(event, app_state, settings, exe_manager, 
                   url_manager, renderer, keys_held, current_time):
    """Xử lý sự kiện nhấn phím"""
    key = event.key
    modifiers = pygame.key.get_mods()
    
    # XÓA DỮ LIỆU BẰNG BACKSPACE
    if app_state.editing_index is not None:
        idx = app_state.editing_index
        global_index = app_state.get_global_sector_index(idx)
        
        if app_state.is_url_mode and key == pygame.K_BACKSPACE:
            handle_url_deletion(app_state, url_manager, renderer)
        elif not app_state.is_url_mode and key == pygame.K_BACKSPACE:
            exe_manager.delete_info(global_index)
            renderer.triangles[idx].reset_data()
            app_state.editing_index = None
    
    # COPY URL với Ctrl+C
    if key == pygame.K_c and modifiers & pygame.KMOD_CTRL:
        if app_state.editing_index is not None and app_state.is_url_mode:
            global_index = app_state.get_global_sector_index(app_state.editing_index)
            url_info = url_manager.get_info(global_index)
            if url_info["url"]:
                pyperclip.copy(url_info["url"])
                print(f"Copied URL to clipboard: {url_info['url']}")
    
    # PASTE URL với Ctrl+V
    if key == pygame.K_v and modifiers & pygame.KMOD_CTRL:
        if app_state.editing_index is not None and app_state.is_url_mode:
            handle_url_input_from_clipboard(app_state, url_manager, renderer)
    
    # Logic Setting Mode
    _handle_setting_mode_keydown(event, app_state, settings)
    
    # Lưu key đang được nhấn
    keys_held[key] = current_time
    return keys_held


def _handle_setting_mode_keydown(event, app_state, settings):
    """Xử lý phím trong chế độ Setting"""
    if not app_state.is_setting_mode:
        return
    
    key = event.key
    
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


def _handle_keyup(event, keys_held):
    """Xử lý sự kiện nhả phím"""
    if event.key in keys_held:
        del keys_held[event.key]
    return keys_held


def _handle_mouse_button_down(event, app_state, settings, url_manager, 
                             renderer, geometry, ui_elements):
    """Xử lý sự kiện nhấn chuột"""
    if not app_state.visible or app_state.is_setting_mode:
        return ui_elements
    
    mouse_pos = pygame.mouse.get_pos()
    hovered_idx = get_hovered_sector(mouse_pos, settings.ui_center, geometry)
    modifiers = pygame.key.get_mods()
    
    # Kiểm tra click vào hình tròn giữa
    if handle_center_circle_click(app_state, mouse_pos, settings):
        # Shift + Chuột trái: Mở dialog cấu hình startup
        if event.button == 1 and (modifiers & pygame.KMOD_SHIFT):
            try:
                from packaging_helper import prompt_ask_startup
                prompt_ask_startup()
            except Exception as e:
                print(f"[ERROR] Failed to show startup dialog: {e}")
            return ui_elements
        
        # Chuột phải vào hình tròn giữa
        if event.button == 3:
            if modifiers & pygame.KMOD_SHIFT:
                # Shift + Chuột phải: Xóa trang hiện tại
                if app_state.remove_current_page():
                    print(f"[PAGE] Page {app_state.current_page + 1}/{app_state.total_pages} deleted")
                    # Không cần reset ở đây, main loop sẽ xử lý
            else:
                # Chuột phải thường: Tạo trang mới
                app_state.add_new_page()
                print(f"[PAGE] New page created: {app_state.current_page + 1}/{app_state.total_pages}")
                # Không cần reset ở đây, main loop sẽ xử lý
            return ui_elements
    
    # Chuột TRÁI
    if event.button == 1:
        ui_elements = _handle_left_click(
            mouse_pos, hovered_idx, app_state, settings, 
            url_manager, renderer, ui_elements
        )
    
    # Chuột PHẢI
    elif event.button == 3:
        _handle_right_click(hovered_idx, modifiers, app_state)
    
    return ui_elements


def _handle_left_click(mouse_pos, hovered_idx, app_state, settings, 
                      url_manager, renderer, ui_elements):
    """Xử lý click chuột trái"""
    # Kiểm tra click trên nút ON/OFF URL
    if (app_state.is_url_mode and ui_elements.get('url_on_rect') 
        and ui_elements.get('url_off_rect')):
        
        clicked_on = False
        if ui_elements['url_on_rect'].collidepoint(mouse_pos):
            toggle_url_tracking(app_state, url_manager, renderer, True)
            clicked_on = True
        elif ui_elements['url_off_rect'].collidepoint(mouse_pos):
            toggle_url_tracking(app_state, url_manager, renderer, False)
            clicked_on = True
        
        # Tự động tắt khung sau khi bấm chọn
        if clicked_on:
            app_state.editing_index = None
            app_state.is_url_mode = False
    
    # Click vào tam giác
    elif hovered_idx is not None:
        _handle_triangle_click(hovered_idx, app_state, settings, 
                              url_manager, renderer)
    
    # Click ra ngoài - đóng UI
    else:
        app_state.editing_index = None
        app_state.is_url_mode = False
    
    return ui_elements


def _handle_triangle_click(local_index, app_state, settings, 
                          url_manager, renderer):
    """Xử lý click vào tam giác"""
    triangle = renderer.triangles[local_index]
    
    # Kiểm tra có URL không
    if triangle.has_url():
        open_url_from_sector(app_state, url_manager, local_index)
        toggle_launcher(app_state, settings, renderer)
    
    # Kiểm tra có EXE/FILE/FOLDER không
    elif triangle.exe_path and (os.path.exists(triangle.exe_path) or os.path.isdir(triangle.exe_path)):
        try:
            open_file_or_folder(triangle.exe_path)
            toggle_launcher(app_state, settings, renderer)
        except Exception as e:
            print(f"Error opening {triangle.exe_path}: {e}")


def _handle_right_click(hovered_idx, modifiers, app_state):
    """Xử lý click chuột phải"""
    if hovered_idx is None:
        return
    
    # Shift + Chuột phải: Mở URL UI
    if modifiers & pygame.KMOD_SHIFT:
        _handle_url_mode_click(hovered_idx, app_state)
    
    # Chuột phải thường: Mở Drop Zone EXE/FILE/FOLDER
    else:
        _handle_exe_mode_click(hovered_idx, app_state)


def _handle_url_mode_click(hovered_idx, app_state):
    """Xử lý chế độ URL"""
    if app_state.editing_index == hovered_idx and app_state.is_url_mode:
        app_state.editing_index = None
        app_state.is_url_mode = False
    elif app_state.editing_index == hovered_idx and not app_state.is_url_mode:
        app_state.is_url_mode = True
    else:
        app_state.editing_index = hovered_idx
        app_state.is_url_mode = True


def _handle_exe_mode_click(hovered_idx, app_state):
    """Xử lý chế độ EXE/FILE/FOLDER"""
    if app_state.editing_index == hovered_idx and not app_state.is_url_mode:
        app_state.editing_index = None
    elif app_state.editing_index == hovered_idx and app_state.is_url_mode:
        app_state.is_url_mode = False
    else:
        app_state.editing_index = hovered_idx
        app_state.is_url_mode = False