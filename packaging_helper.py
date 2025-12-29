import os
import sys
import json
import traceback
import tkinter as tk
from tkinter import messagebox
try:
    import winreg as reg
except Exception:
    reg = None

APP_NAME = "PentaMI"


def _appdata_dir():
    path = os.getenv("APPDATA") or os.path.expanduser("~")
    return os.path.join(path, APP_NAME)


def _config_path():
    d = _appdata_dir()
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "settings.json")


def load_config():
    p = _config_path()
    if not os.path.exists(p):
        return {}
    try:
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_config(cfg: dict):
    p = _config_path()
    with open(p, "w", encoding="utf-8") as f:
        json.dump(cfg, f)


def get_executable_path():
    if getattr(sys, "frozen", False):
        return sys.executable
    return os.path.abspath(sys.argv[0])


def add_to_startup(app_name: str, file_path: str) -> bool:
    if reg is None:
        return False
    try:
        key = reg.HKEY_CURRENT_USER
        key_value = r"Software\Microsoft\Windows\CurrentVersion\Run"
        open_key = reg.OpenKey(key, key_value, 0, reg.KEY_SET_VALUE)
        reg.SetValueEx(open_key, app_name, 0, reg.REG_SZ, file_path)
        reg.CloseKey(open_key)
        return True
    except Exception:
        return False


def remove_from_startup(app_name: str) -> bool:
    if reg is None:
        return False
    try:
        key = reg.HKEY_CURRENT_USER
        key_value = r"Software\Microsoft\Windows\CurrentVersion\Run"
        open_key = reg.OpenKey(key, key_value, 0, reg.KEY_SET_VALUE)
        try:
            reg.DeleteValue(open_key, app_name)
        except FileNotFoundError:
            pass
        reg.CloseKey(open_key)
        return True
    except Exception:
        return False


def prompt_ask_startup():
    """Show dialog asking user to enable Windows startup.
    This can be called multiple times by the user.
    """
    root = tk.Tk()
    root.withdraw()
    try:
        title = f"{APP_NAME} — Launch on Startup"
        msg = "Do you want to launch this application automatically when Windows starts?"
        res = messagebox.askyesno(title, msg)
        exe = get_executable_path()
        if res:
            add_to_startup(APP_NAME, exe)
            cfg = load_config()
            cfg["run_on_startup"] = True
            save_config(cfg)
            messagebox.showinfo("Success", f"{APP_NAME} will start automatically on next Windows startup.")
        else:
            remove_from_startup(APP_NAME)
            cfg = load_config()
            cfg["run_on_startup"] = False
            save_config(cfg)
            messagebox.showinfo("Changed", f"{APP_NAME} will not start automatically.")
    except Exception:
        traceback.print_exc()
    finally:
        try:
            root.destroy()
        except Exception:
            pass


def ensure_startup_prompt():
    """On first run, ask about startup.
    This checks if we've already asked before.
    """
    cfg = load_config()
    if cfg.get("asked_startup"):
        return
    
    root = tk.Tk()
    root.withdraw()
    try:
        title = f"{APP_NAME} — Launch on Startup"
        msg = "Would you like %s to start automatically when Windows starts?" % APP_NAME
        res = messagebox.askyesno(title, msg)
        exe = get_executable_path()
        if res:
            add_to_startup(APP_NAME, exe)
            cfg["run_on_startup"] = True
        else:
            remove_from_startup(APP_NAME)
            cfg["run_on_startup"] = False
        cfg["asked_startup"] = True
        save_config(cfg)
    except Exception:
        traceback.print_exc()
    finally:
        try:
            root.destroy()
        except Exception:
            pass


if __name__ == "__main__":
    # For quick testing: run the prompt
    prompt_ask_startup()
