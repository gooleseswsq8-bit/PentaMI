import ctypes
from config.constants import *

class HotkeyManager:
    @staticmethod
    def is_key_pressed(vk_code):
        if vk_code is None:
            return False
        return ctypes.windll.user32.GetAsyncKeyState(vk_code) & 0x8000
    
    @staticmethod
    def get_key_name(vk_code):
        if vk_code == VK_RETURN:
            return "ENTER"
        if vk_code == VK_ESCAPE:
            return "ESC"
        if vk_code in [VK_LSHIFT, VK_RSHIFT, VK_SHIFT]:
            return "SHIFT"
        if vk_code in [VK_LCONTROL, VK_RCONTROL, VK_CONTROL]:
            return "CTRL"
        if vk_code in [VK_LMENU, VK_RMENU, VK_MENU]:
            return "ALT"
        if vk_code == VK_XBUTTON1:
            return "MB4"
        if vk_code == VK_XBUTTON2:
            return "MB5"        
        scan_code = ctypes.windll.user32.MapVirtualKeyW(vk_code, 0)
        if scan_code:
            buf = ctypes.create_unicode_buffer(32)
            if ctypes.windll.user32.GetKeyNameTextW(scan_code << 16, buf, 32):
                return buf.value.upper()
        return f"KEY {vk_code}"
    
    @staticmethod
    def format_key_combination(modifiers, key):
        mod_str = []
        has_shift = any(m in [VK_LSHIFT, VK_RSHIFT, VK_SHIFT] for m in modifiers)
        has_ctrl = any(m in [VK_LCONTROL, VK_RCONTROL, VK_CONTROL] for m in modifiers)
        has_alt = any(m in [VK_LMENU, VK_RMENU, VK_MENU] for m in modifiers)
        
        if has_ctrl:
            mod_str.append("Ctrl")
        if has_shift:
            mod_str.append("Shift")
        if has_alt:
            mod_str.append("Alt")
        
        k_str = HotkeyManager.get_key_name(key) if key else ""
        
        if mod_str:
            return " + ".join(mod_str) + (" + " + k_str if k_str else "")
        return k_str
    
    @staticmethod
    def is_combination_pressed(saved_modifiers, saved_key):
        if not saved_key and not saved_modifiers:
            return False
        
        if saved_key:
            if not HotkeyManager.is_key_pressed(saved_key):
                return False
        
        need_shift = any(m in [VK_LSHIFT, VK_RSHIFT, VK_SHIFT] for m in saved_modifiers)
        need_ctrl = any(m in [VK_LCONTROL, VK_RCONTROL, VK_CONTROL] for m in saved_modifiers)
        need_alt = any(m in [VK_LMENU, VK_RMENU, VK_MENU] for m in saved_modifiers)
        
        is_shift_down = (HotkeyManager.is_key_pressed(VK_SHIFT) or 
                        HotkeyManager.is_key_pressed(VK_LSHIFT) or 
                        HotkeyManager.is_key_pressed(VK_RSHIFT))
        is_ctrl_down = (HotkeyManager.is_key_pressed(VK_CONTROL) or 
                       HotkeyManager.is_key_pressed(VK_LCONTROL) or 
                       HotkeyManager.is_key_pressed(VK_RCONTROL))
        is_alt_down = (HotkeyManager.is_key_pressed(VK_MENU) or 
                      HotkeyManager.is_key_pressed(VK_LMENU) or 
                      HotkeyManager.is_key_pressed(VK_RMENU))
        
        if need_shift and not is_shift_down:
            return False
        if need_ctrl and not is_ctrl_down:
            return False
        if need_alt and not is_alt_down:
            return False
        
        if not need_shift and is_shift_down:
            return False
        if not need_ctrl and is_ctrl_down:
            return False
        if not need_alt and is_alt_down:
            return False
        
        return True
    
    @staticmethod
    def detect_key_combination():
        current_mods = set()
        if (HotkeyManager.is_key_pressed(VK_SHIFT) or 
            HotkeyManager.is_key_pressed(VK_LSHIFT) or 
            HotkeyManager.is_key_pressed(VK_RSHIFT)):
            current_mods.add(VK_SHIFT)
        if (HotkeyManager.is_key_pressed(VK_CONTROL) or 
            HotkeyManager.is_key_pressed(VK_LCONTROL) or 
            HotkeyManager.is_key_pressed(VK_RCONTROL)):
            current_mods.add(VK_CONTROL)
        if (HotkeyManager.is_key_pressed(VK_MENU) or 
            HotkeyManager.is_key_pressed(VK_LMENU) or 
            HotkeyManager.is_key_pressed(VK_RMENU)):
            current_mods.add(VK_MENU)
        
        found_key = None
        check_ranges = (list(range(0x30, 0x5B)) + 
                       list(range(0x70, 0x88)) + 
                       [VK_SPACE, VK_TAB, VK_SLASH, VK_PERIOD, 0xC0,
                        VK_XBUTTON1, VK_XBUTTON2])  # Thêm các nút chuột
        
        for vk in check_ranges:
            if HotkeyManager.is_key_pressed(vk):
                found_key = vk
                break
        
        return current_mods, found_key