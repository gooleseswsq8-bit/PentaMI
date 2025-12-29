from core.hotkey import HotkeyManager
from config.constants import *

def handle_hotkeys(app_state, settings, renderer, mb4_was_pressed, mb5_was_pressed):
    """Xử lý tất cả hotkey hệ thống"""
    from handlers.app_handler import toggle_launcher, handle_setting_toggle
    
    shift_down = _is_shift_pressed()
    ctrl_down = _is_ctrl_pressed()
    alt_down = _is_alt_pressed()
    
    if not app_state.can_toggle():
        return mb4_was_pressed, mb5_was_pressed
    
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
    mb4_was_pressed, mb5_was_pressed = _handle_mouse_buttons(
        shift_down, ctrl_down, alt_down, 
        mb4_was_pressed, mb5_was_pressed,
        app_state, settings, renderer
    )
    
    return mb4_was_pressed, mb5_was_pressed


def _is_shift_pressed():
    """Kiểm tra Shift đang được nhấn"""
    return (HotkeyManager.is_key_pressed(VK_SHIFT) or 
            HotkeyManager.is_key_pressed(VK_LSHIFT) or 
            HotkeyManager.is_key_pressed(VK_RSHIFT))


def _is_ctrl_pressed():
    """Kiểm tra Ctrl đang được nhấn"""
    return (HotkeyManager.is_key_pressed(VK_CONTROL) or 
            HotkeyManager.is_key_pressed(VK_LCONTROL) or 
            HotkeyManager.is_key_pressed(VK_RCONTROL))


def _is_alt_pressed():
    """Kiểm tra Alt đang được nhấn"""
    return (HotkeyManager.is_key_pressed(VK_MENU) or 
            HotkeyManager.is_key_pressed(VK_LMENU) or 
            HotkeyManager.is_key_pressed(VK_RMENU))


def _handle_mouse_buttons(shift_down, ctrl_down, alt_down, 
                         mb4_was_pressed, mb5_was_pressed,
                         app_state, settings, renderer):
    """Xử lý nút chuột phụ"""
    from handlers.app_handler import toggle_launcher
    
    mb4_pressed = HotkeyManager.is_key_pressed(VK_XBUTTON1)
    mb5_pressed = HotkeyManager.is_key_pressed(VK_XBUTTON2)
    any_mod = shift_down or ctrl_down or alt_down
    
    if any_mod:
        if (mb4_pressed and not mb4_was_pressed) or (mb5_pressed and not mb5_was_pressed):
            toggle_launcher(app_state, settings, renderer)
    
    return mb4_pressed, mb5_pressed


def update_setting_mode(app_state):
    """Cập nhật trạng thái Setting Mode"""
    if not app_state.is_setting_mode:
        return
    
    detected_modifiers, detected_key = HotkeyManager.detect_key_combination()
    if detected_key or detected_modifiers:
        app_state.detected_modifiers = detected_modifiers
        app_state.detected_key = detected_key
        app_state.key_combination_detected = True