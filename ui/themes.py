class ColorTheme:
    COLOR_IDLE = (70, 70, 70)
    COLOR_HOVER = (180, 180, 180)
    COLOR_OUTLINE = (0, 0, 0)
    COLOR_BOX = (40, 40, 40)
    COLOR_TEXT_WHITE = (255, 255, 255)
    CHROMA_KEY = (255, 0, 255)

class FontTheme:
    def __init__(self):
        import pygame
        pygame.font.init()
        self.font_normal = pygame.font.SysFont('Arial', 20)
        self.font_small = pygame.font.SysFont('Arial', 16)
        self.font_large = pygame.font.SysFont('Arial', 24, bold=True)

class Geometry:
    def __init__(self, screen_width, screen_height, num_sides):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.center = (screen_width // 2, screen_height // 2)
        self.radius = int(100 * 5 / 7)
        self.center_circle_radius = int(35 * 5 / 7)
        self.num_sides = num_sides  # Thêm thuộc tính này