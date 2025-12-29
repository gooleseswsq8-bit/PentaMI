# --- Windows API Constants ---
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x80000
WS_EX_TOPMOST = 0x00000008
LWA_COLORKEY = 1

# Virtual Key Codes
VK_SHIFT = 0x10
VK_CONTROL = 0x11
VK_MENU = 0x12  # Alt
VK_LSHIFT = 0xA0
VK_RSHIFT = 0xA1
VK_LCONTROL = 0xA2
VK_RCONTROL = 0xA3
VK_LMENU = 0xA4
VK_RMENU = 0xA5
VK_SLASH = 0xBF  # /
VK_PERIOD = 0xBE  # .
VK_RETURN = 0x0D
VK_ESCAPE = 0x1B
VK_SPACE = 0x20
VK_TAB = 0x09
VK_XBUTTON1 = 0x05  # MB4 (nút chuột phụ 1)
VK_XBUTTON2 = 0x06  # MB5 (nút chuột phụ 2)

# Ứng dụng constants
WIDTH, HEIGHT = 600, 600
NUM_SIDES = 5
SECTORS_PER_PAGE = NUM_SIDES  # 5 sectors mỗi trang
FADE_SPEED = 1.0 / (0.4 * 60)
CHROMA_KEY = (255, 0, 255)

# Kích thước icon trong tam giác (tỷ lệ so với tam giác)
ICON_SCALE_FACTOR = 0.7
# Kích thước drop zone
DROP_ZONE_WIDTH = 200
DROP_ZONE_HEIGHT = 100
# Kích thước UI URL
URL_UI_WIDTH = 350
URL_UI_HEIGHT = 200
URL_SQUARE_SIZE = 40  # Kích thước hình vuông cho URL

# Trạng thái tracking
TRACKING_ON = True
TRACKING_OFF = False
URL_UI_WIDTH = 400
URL_UI_HEIGHT = 220
URL_SQUARE_SIZE = 60