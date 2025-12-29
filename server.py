from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import json
import os
import time
import sys
from urllib.parse import urlparse

app = FastAPI()

# CẤU HÌNH CORS ĐẦY ĐỦ
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Fix relative path issue for frozen executable
def get_base_dir():
    """Get correct base directory whether running from script or exe"""
    # First check if environment variable is set (from main.py)
    env_dir = os.environ.get('PENTAMI_BASE_DIR')
    if env_dir:
        return env_dir
    
    # Otherwise determine based on execution context
    if getattr(sys, 'frozen', False):
        # Running as exe
        return os.path.dirname(sys.executable)
    else:
        # Running as script
        return os.path.dirname(os.path.abspath(__file__))

BASE_DIR = get_base_dir()
URL_JSON_PATH = os.path.join(BASE_DIR, "memory", "URL.json")

print(f"[SERVER] Base directory: {BASE_DIR}")
print(f"[SERVER] URL.json path: {URL_JSON_PATH}")

class VisitData(BaseModel):
    url: str
    title: str
    sector_id: Optional[int] = None  # Thêm field sector_id

def get_domain(url: str) -> str:
    """Lấy domain chính để so sánh"""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc
        if domain.startswith("www."):
            domain = domain[4:]
        return domain.lower()
    except:
        return ""

@app.post("/track")
async def track_visit(data: VisitData):
    print(f"[TRACK] Received tracking data:")
    print(f"        URL: {data.url}")
    print(f"        Title: {data.title[:50]}...")
    print(f"        Sector ID: {data.sector_id}")
    
    try:
        # 1. Kiểm tra file tồn tại
        if not os.path.exists(URL_JSON_PATH):
            print(f"[ERROR] File {URL_JSON_PATH} does not exist")
            return {"status": "error", "message": "File URL.json missing"}
            
        # 2. Đọc cấu hình hiện tại
        with open(URL_JSON_PATH, 'r', encoding='utf-8') as f:
            url_config = json.load(f)

        updated = False
        incoming_domain = get_domain(data.url)
        print(f"[INFO] Incoming domain: {incoming_domain}")

        # 3. Logic mới: Ưu tiên sử dụng sector_id từ request
        if data.sector_id is not None:
            # Sử dụng sector_id từ tracker.js
            sector_id = str(data.sector_id)
            print(f"[INFO] Using sector_id from request: {sector_id}")
            
            if sector_id in url_config:
                info = url_config[sector_id]
                if info.get("tracking") is True:
                    current_url = info.get("url", "")
                    config_domain = get_domain(current_url)
                    
                    print(f"        Config domain: {config_domain}")
                    print(f"        Incoming domain: {incoming_domain}")
                    
                    # Kiểm tra domain phù hợp
                    if config_domain and incoming_domain and config_domain == incoming_domain:
                        print(f"        [MATCH] Domain matched for sector {sector_id}")
                        
                        if current_url != data.url:
                            print(f"        [UPDATE] Updating Sector {sector_id}:")
                            print(f"                 From: {current_url}")
                            print(f"                 To: {data.url}")
                            
                            # Cập nhật URL trong JSON
                            url_config[sector_id]["url"] = data.url
                            
                            # Cập nhật last_state
                            url_config[sector_id]["last_state"] = {
                                "url": data.url,
                                "title": data.title,
                                "timestamp": time.time(),
                                "scroll_position": 0
                            }
                            
                            updated = True
                        else:
                            print(f"        [INFO] URL unchanged for sector {sector_id}")
                    else:
                        print(f"        [NO_MATCH] Domain not matched: {config_domain} != {incoming_domain}")
                else:
                    print(f"        [SKIP] Tracking is OFF for sector {sector_id}")
            else:
                print(f"        [ERROR] Sector {sector_id} not found in config")
        else:
            # Fallback: Duyệt qua tất cả sectors (logic cũ)
            print("[INFO] No sector_id provided, scanning all sectors...")
            for sector_id, info in url_config.items():
                sector_num = int(sector_id)
                print(f"\n[CHECK] Checking sector {sector_id}...")
                
                if info.get("tracking") is True:
                    current_url = info.get("url", "")
                    config_domain = get_domain(current_url)
                    
                    print(f"        Config domain: {config_domain}")
                    print(f"        Incoming domain: {incoming_domain}")
                    
                    if config_domain and incoming_domain and config_domain == incoming_domain:
                        print(f"        [MATCH] Domain matched!")
                        
                        if current_url != data.url:
                            print(f"        [UPDATE] Updating Sector {sector_id}:")
                            print(f"                 From: {current_url}")
                            print(f"                 To: {data.url}")
                            
                            url_config[sector_id]["url"] = data.url
                            url_config[sector_id]["last_state"] = {
                                "url": data.url,
                                "title": data.title,
                                "timestamp": time.time(),
                                "scroll_position": 0
                            }
                            
                            updated = True
                        else:
                            print(f"        [INFO] URL unchanged")
                    else:
                        print(f"        [NO_MATCH] Domain not matched: {config_domain} != {incoming_domain}")
                else:
                    print(f"        [SKIP] Tracking is OFF for sector {sector_id}")

        # 4. Nếu có thay đổi, ghi đè lại file URL.json
        if updated:
            with open(URL_JSON_PATH, 'w', encoding='utf-8') as f:
                json.dump(url_config, f, indent=2, ensure_ascii=False)
            print(f"\n[SUCCESS] File {URL_JSON_PATH} updated successfully!")
            return {"status": "updated", "message": "URL updated"}
        else:
            print(f"\n[INFO] No updates were made.")
            return {"status": "ignored", "message": "No matching tracking enabled sectors"}
        
    except Exception as e:
        print(f"\n[ERROR] Server Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return {"status": "error", "message": str(e)}

@app.get("/")
async def root():
    return {"message": "Local Web Tracker Server is running"}

@app.get("/test")
async def test():
    """Endpoint test để kiểm tra server"""
    # Ensure the JSON file exists
    if not os.path.exists(URL_JSON_PATH):
        print(f"[WARNING] URL.json not found at {URL_JSON_PATH}, creating default...")
        os.makedirs(os.path.dirname(URL_JSON_PATH), exist_ok=True)
        default_data = {}
        for i in range(1, 9):
            default_data[str(i)] = {
                "url": None,
                "name": None,
                "tracking": False,
                "last_state": None
            }
        with open(URL_JSON_PATH, 'w', encoding='utf-8') as f:
            json.dump(default_data, f, indent=2, ensure_ascii=False)
    
    return {"status": "ok", "message": "Server is working", "path": URL_JSON_PATH}

@app.options("/track")
async def options_track():
    """Handle OPTIONS request for CORS"""
    return {
        "status": "ok",
        "message": "CORS preflight"
    }

if __name__ == "__main__":
    import uvicorn
    print("=" * 60)
    print("STARTING FastAPI Server on http://127.0.0.1:8000")
    print(f"Using URL.json path: {os.path.abspath(URL_JSON_PATH)}")
    print("=" * 60)
    
    # Kiểm tra file tồn tại
    if not os.path.exists(URL_JSON_PATH):
        print(f"[WARNING] {URL_JSON_PATH} does not exist!")
        os.makedirs(os.path.dirname(URL_JSON_PATH), exist_ok=True)
        default_data = {}
        for i in range(1, 9):
            default_data[str(i)] = {
                "url": None,
                "name": None,
                "tracking": False,
                "last_state": None
            }
        with open(URL_JSON_PATH, 'w', encoding='utf-8') as f:
            json.dump(default_data, f, indent=2, ensure_ascii=False)
        print(f"[INFO] Created new {URL_JSON_PATH} with default structure")
    
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")