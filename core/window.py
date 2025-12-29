import ctypes
import ctypes.wintypes  # Add this import
import pygame
from config.constants import *

class WindowManager:
    @staticmethod
    def set_transparent_window(hwnd):
        style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_LAYERED | WS_EX_TOPMOST)
        chroma_key = 255 + (0 << 8) + (255 << 16)  # Magenta
        ctypes.windll.user32.SetLayeredWindowAttributes(hwnd, chroma_key, 0, LWA_COLORKEY)
    
    @staticmethod
    def move_window_to_mouse(screen_width, screen_height):
        cursor_pos = ctypes.wintypes.POINT()  # Now this will work
        ctypes.windll.user32.GetCursorPos(ctypes.byref(cursor_pos))
        mouse_x, mouse_y = cursor_pos.x, cursor_pos.y
        
        screen_width_total = ctypes.windll.user32.GetSystemMetrics(0)
        screen_height_total = ctypes.windll.user32.GetSystemMetrics(1)
        
        target_win_x = mouse_x - screen_width // 2
        target_win_y = mouse_y - screen_height // 2
        
        actual_win_x = max(0, min(target_win_x, screen_width_total - screen_width))
        actual_win_y = max(0, min(target_win_y, screen_height_total - screen_height))
        
        hwnd = pygame.display.get_wm_info()["window"]
        ctypes.windll.user32.SetWindowPos(hwnd, 0, actual_win_x, actual_win_y, 0, 0, 0x0001)
        
        rel_x = mouse_x - actual_win_x
        rel_y = mouse_y - actual_win_y
        
        return (rel_x, rel_y)