import pygame
import time
import math
import subprocess
import atexit
import signal
import sys
import os
import threading

from config.constants import *
from config.settings import AppSettings, ExeManager, URLManager
from ui.themes import ColorTheme, FontTheme, Geometry
from ui.renderer import UIRenderer
from core.window import WindowManager
from core.state import AppState

from handlers.event_handler import handle_events
from handlers.hotkey_handler import handle_hotkeys, update_setting_mode
from handlers.app_handler import get_hovered_sector
from handlers.app_handler import handle_name_input_keypress

def start_fastapi_server():
    """Khởi động FastAPI server"""
    try:
        print("[INFO] Starting FastAPI server...")
        import requests
        try:
            requests.get("http://127.0.0.1:8000/test", timeout=1)
            print("[SUCCESS] Server already running")
            return None
        except:
            pass
        
        # Check if running as frozen executable (PyInstaller)
        is_frozen = getattr(sys, 'frozen', False)
        base_dir = os.path.dirname(os.path.abspath(__file__)) if not is_frozen else os.path.dirname(sys.executable)
        
        if is_frozen:
            # For frozen executable: Run server in a thread
            print("[INFO] Running in frozen mode - starting server in thread")
            return start_server_in_thread(base_dir)
        else:
            # For development: Use subprocess with Python executable
            server_path = os.path.join(base_dir, "server.py")
            
            if not os.path.exists(server_path):
                print(f"[ERROR] server.py not found at {server_path}")
                return None
            
            creation_flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
            server_process = subprocess.Popen(
                [sys.executable, server_path],
                creationflags=creation_flags,
                cwd=base_dir
            )
            time.sleep(3)
            return server_process
    except Exception as e:
        print(f"[ERROR] Failed to start server: {e}")
        return None

def start_server_in_thread(base_dir):
    """Run FastAPI server in a background thread (for frozen executable)"""
    try:
        # Add base_dir to sys.path so imports work correctly
        if base_dir not in sys.path:
            sys.path.insert(0, base_dir)
        
        # Set environment variable for server.py to know the base directory
        os.environ['PENTAMI_BASE_DIR'] = base_dir
        
        # Import and run the server
        from server import app
        import uvicorn
        
        # Create a daemon thread to run the server
        def run_server():
            try:
                uvicorn.run(
                    app,
                    host="127.0.0.1",
                    port=8000,
                    log_level="warning",  # Reduce log noise
                    access_log=False
                )
            except Exception as e:
                print(f"[ERROR] Server thread failed: {e}")
        
        server_thread = threading.Thread(target=run_server, daemon=True)
        server_thread.start()
        print("[SUCCESS] Server started in thread")
        time.sleep(1)  # Give server time to start
        return server_thread
    except Exception as e:
        print(f"[ERROR] Failed to start server in thread: {e}")
        import traceback
        traceback.print_exc()
        return None

def terminate_server(process):
    """Terminate server process or thread"""
    if process:
        try:
            # If it's a thread object, it will be daemonized and terminate with the app
            if isinstance(process, threading.Thread):
                # Daemon threads will automatically terminate
                print("[INFO] Server thread will terminate with application")
                return
            
            # If it's a subprocess, terminate it
            if isinstance(process, subprocess.Popen):
                if sys.platform == "win32":
                    process.terminate()
                else:
                    process.send_signal(signal.SIGTERM)
        except Exception as e:
            print(f"[WARNING] Error terminating server: {e}")

def load_current_page_data(app_state, exe_manager, url_manager, renderer):
    """Load dữ liệu cho trang hiện tại"""
    print(f"[PAGE] Loading data for page {app_state.current_page + 1}/{app_state.total_pages}")
    
    for i in range(SECTORS_PER_PAGE):
        global_index = app_state.get_global_sector_index(i)
        
        # Reset trước khi load dữ liệu mới
        renderer.triangles[i].reset_data()
        renderer.triangles[i].reset_url_data()
        
        # Load EXE/FILE data
        exe_info = exe_manager.get_info(global_index)
        if exe_info["exe_path"] or exe_info["icon_path"]:
            renderer.triangles[i].load_data(exe_info["icon_path"], exe_info["exe_path"])
        
        # Load URL data
        url_info = url_manager.get_info(global_index)
        if url_info["url"]:
            renderer.triangles[i].load_url_data(
                url_info["url"],
                url_info["name"],
                url_info["tracking"],
                url_info["last_state"]
            )
    
    print(f"[PAGE] Page {app_state.current_page + 1}/{app_state.total_pages} loaded successfully")

def main():
    pygame.init()
    
    # Show startup prompt only on frozen executable (first run)
    if getattr(sys, 'frozen', False):
        try:
            from packaging_helper import ensure_startup_prompt
            ensure_startup_prompt()
        except Exception as e:
            print(f"[DEBUG] Startup prompt skipped: {e}")
    
    server_process = start_fastapi_server()
    
    try:
        # --- KHỞI TẠO ---
        settings = AppSettings()
        exe_manager = ExeManager()
        url_manager = URLManager()
        app_state = AppState()
        
        screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.NOFRAME)
        hwnd = pygame.display.get_wm_info()["window"]
        WindowManager.set_transparent_window(hwnd)
        
        colors = ColorTheme()
        fonts = FontTheme()
        geometry = Geometry(WIDTH, HEIGHT, NUM_SIDES)
        renderer = UIRenderer(screen, colors, fonts, geometry)
        
        renderer.init_triangles(NUM_SIDES)
        
        # Load dữ liệu cho trang đầu tiên
        load_current_page_data(app_state, exe_manager, url_manager, renderer)
        
        # Biến theo dõi trang hiện tại
        current_page = app_state.current_page
        
        # --- CLEANUP ---
        def cleanup():
            nonlocal server_process
            if server_process: terminate_server(server_process)
            pygame.quit()
        atexit.register(cleanup)
        
        # --- LOOP VARIABLES ---
        clock = pygame.time.Clock()
        running = True
        mb4_was_pressed = False
        mb5_was_pressed = False
        ui_elements = {'url_ui_rect': None, 'url_on_rect': None, 'url_off_rect': None}
        ui_rects = {}
        keys_held = {}
        
        # Biến Sync
        last_sync_time = time.time()
        sync_interval = 2
        
        while running:
            current_time = time.time()
            mouse_pos = pygame.mouse.get_pos()
            
            # --- KIỂM TRA CHUYỂN TRANG ---
            if current_page != app_state.current_page:
                print(f"[PAGE] Page changed from {current_page + 1} to {app_state.current_page + 1}")
                # Reset UI state khi chuyển trang
                app_state.editing_index = None
                app_state.is_url_mode = False
                app_state.input_active = False
                
                # Load dữ liệu cho trang mới
                load_current_page_data(app_state, exe_manager, url_manager, renderer)
                current_page = app_state.current_page
            
            # --- EVENTS ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT: running = False

                if event.type == pygame.KEYDOWN:
                    if app_state.is_url_mode and app_state.input_active:
                        handle_name_input_keypress(event, app_state, url_manager, renderer)
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if app_state.is_url_mode and ui_rects:
                            if "name_input" in ui_rects and ui_rects["name_input"].collidepoint(event.pos):
                                app_state.input_active = True
                                global_index = app_state.get_global_sector_index(app_state.editing_index)
                                current_info = url_manager.get_info(global_index)
                                app_state.input_text = current_info["name"] if current_info["name"] else ""
                                continue
                            
                            app_state.input_active = False

                            if "paste_btn" in ui_rects and ui_rects["paste_btn"].collidepoint(event.pos):
                                from handlers.app_handler import handle_url_input_from_clipboard
                                handle_url_input_from_clipboard(app_state, url_manager, renderer)
                                continue

                            elif "tracking_btn" in ui_rects and ui_rects["tracking_btn"].collidepoint(event.pos):
                                idx = app_state.editing_index
                                if idx is not None:
                                    global_index = app_state.get_global_sector_index(idx)
                                    info = url_manager.get_info(global_index)
                                    # Toggle Tracking
                                    new_track = not info["tracking"]
                                    url_manager.update_info(global_index, tracking=new_track)
                                    
                                    # Cập nhật UI ngay lập tức
                                    updated_info = url_manager.get_info(global_index)
                                    renderer.triangles[idx].load_url_data(
                                        updated_info["url"],
                                        updated_info["name"],
                                        updated_info["tracking"],
                                        updated_info["last_state"]
                                    )
                                    print(f"[TRACK] Tracking {'ENABLED' if new_track else 'DISABLED'} for sector {idx+1}")

                            elif "rename_btn" in ui_rects and ui_rects["rename_btn"].collidepoint(event.pos):
                                app_state.input_active = True
                                app_state.input_text = ""
                            
                            elif "delete_btn" in ui_rects and ui_rects["delete_btn"].collidepoint(event.pos):
                                from handlers.app_handler import handle_url_deletion
                                handle_url_deletion(app_state, url_manager, renderer)
                                continue
                            
                            if "ui_rect" in ui_rects and ui_rects["ui_rect"].collidepoint(event.pos):
                                continue

                result = handle_events(event, app_state, settings, exe_manager, url_manager,
                    renderer, geometry, keys_held, current_time, ui_elements)
                running = result['running']
                keys_held = result['keys_held']
                ui_elements = result['ui_elements']
            
            # --- HOTKEYS ---
            mb4_was_pressed, mb5_was_pressed = handle_hotkeys(
                app_state, settings, renderer, mb4_was_pressed, mb5_was_pressed
            )
            update_setting_mode(app_state)
            
            # --- DRAW ---
            screen.fill(CHROMA_KEY)
            if app_state.visible:
                if settings.ui_center == (0, 0): settings.ui_center = geometry.center
                dx, dy = mouse_pos[0] - settings.ui_center[0], mouse_pos[1] - settings.ui_center[1]
                app_state.update_center_fade(math.hypot(dx, dy) < geometry.center_circle_radius, FADE_SPEED)
                
                renderer.draw_main_ui(mouse_pos, settings.ui_center, app_state.center_fade, 
                                     app_state.is_setting_mode, app_state)
                
                if app_state.editing_index is not None and not app_state.is_url_mode:
                    renderer.draw_drop_zone(settings.ui_center, app_state.editing_index, app_state)
                
                if app_state.editing_index is not None and app_state.is_url_mode:
                    # Lấy global index thay vì local index
                    global_index = app_state.get_global_sector_index(app_state.editing_index)
                    ui_rects = renderer.draw_url_ui(settings.ui_center, app_state.editing_index, url_manager, app_state)
                else:
                    ui_rects = {}
                
                if app_state.is_setting_mode:
                    renderer.draw_setting_ui(settings.ui_center, geometry.radius, app_state.detected_modifiers,
                        app_state.detected_key, settings.custom_modifiers, settings.custom_key, app_state.key_combination_detected)
            
            pygame.display.flip()
            
            # --- LOGIC SYNC MỚI ---
            if current_time - last_sync_time >= sync_interval:
                last_sync_time = current_time
                
                # Reload dữ liệu từ file URL.json
                url_manager.load_data()
                
                for i in range(SECTORS_PER_PAGE):
                    global_index = app_state.get_global_sector_index(i)
                    file_info = url_manager.get_info(global_index)
                    
                    if file_info["tracking"]:
                        current_ui_url = renderer.triangles[i].url
                        file_url = file_info["url"]
                        
                        if file_url and file_url != current_ui_url:
                            print(f"[SYNC] Detected update for sector {i+1} (page {app_state.current_page+1}): {file_url[:40]}...")
                            renderer.triangles[i].load_url_data(
                                file_url,
                                file_info["name"],
                                True,
                                file_info["last_state"]
                            )

            clock.tick(60)
            
    except Exception as e:
        import traceback
        traceback.print_exc()
    finally:
        if server_process: terminate_server(server_process)
        pygame.quit()

if __name__ == "__main__":
    main()