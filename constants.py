"""
Game constants for the Artillery Game
"""
import math

# Screen dimensions
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
WORLD_HEIGHT = 1600  # Extended battlefield height for viewport system
FPS = 60

# Colors - WWI/WWII Battlefield theme
COLOR_SKY = (135, 135, 120)  # Overcast sky
COLOR_GROUND = (90, 70, 50)  # Muddy ground
COLOR_GRASS = (75, 85, 60)  # Dead grass
COLOR_TRENCH = (60, 50, 40)  # Darker mud
COLOR_CRATER = (70, 60, 50)  # Crater color
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_RED = (200, 50, 50)
COLOR_ORANGE = (255, 150, 0)
COLOR_YELLOW = (255, 255, 100)
COLOR_GRAY = (100, 100, 100)
COLOR_LIGHT_GRAY = (180, 180, 180)
COLOR_DARK_GRAY = (60, 60, 60)
COLOR_GREEN = (50, 150, 50)
COLOR_SMOKE_GRAY = (150, 150, 150)

# UI Colors
COLOR_UI_BG = (40, 40, 40, 200)  # Semi-transparent dark gray
COLOR_UI_TEXT = (220, 220, 220)
COLOR_UI_HIGHLIGHT = (255, 200, 50)
COLOR_HE_COLOR = (200, 50, 50)
COLOR_SMOKE_COLOR = (180, 180, 180)

# Cannon settings
CANNON_X = SCREEN_WIDTH // 2
CANNON_Y = 1600 - 80  # Near bottom of extended battlefield (1600px total)
CANNON_SIZE = 30
CANNON_BARREL_LENGTH = 50

# Direction (Azimuth) settings
MIN_DIRECTION = -25  # degrees (25° left)
MAX_DIRECTION = 25   # degrees (25° right)
DIRECTION_STEP = 1   # degrees per key press

# Elevation angle settings
MIN_ANGLE = 30  # degrees
MAX_ANGLE = 60  # degrees
ANGLE_STEP = 1  # degrees per key press

# Charge settings (powder charges 1-4)
CHARGES = {
    1: {"velocity": 150, "range_min": 0, "range_max": 250, "color": (100, 200, 100)},
    2: {"velocity": 250, "range_min": 200, "range_max": 400, "color": (200, 200, 100)},
    3: {"velocity": 350, "range_min": 350, "range_max": 550, "color": (255, 150, 50)},
    4: {"velocity": 450, "range_min": 500, "range_max": 700, "color": (200, 50, 50)}
}

# Physics
GRAVITY = 400  # Scaled gravity for game (pixels/s²)
PROJECTILE_RADIUS = 5

# Ammunition types
AMMO_HE = "HE"
AMMO_SMOKE = "SMOKE"
HE_SHELLS = 15
SMOKE_SHELLS = 30  # 2x smoke rounds

# Smoke effect settings
SMOKE_BILLOW_TIME = 1.0  # seconds to expand
SMOKE_LINGER_TIME = 2.5  # seconds to remain visible
SMOKE_FADE_TIME = 1.0    # seconds to fade away
SMOKE_MAX_RADIUS = 40    # maximum smoke cloud radius

# Explosion settings
EXPLOSION_DURATION = 0.5  # seconds
EXPLOSION_MAX_RADIUS = 50

# Grid system for map
GRID_COLS = 10  # A-J
GRID_ROWS = 10  # 1-10
GRID_LETTERS = "ABCDEFGHIJ"

# Target settings
TARGET_RADIUS = 15
NUM_TARGETS_CLOSE = 3   # Charge 1 zone
NUM_TARGETS_MID = 5     # Charge 2-3 zone
NUM_TARGETS_FAR = 4     # Charge 4 zone

# Scoring
SCORE_CLOSE = 50
SCORE_MID = 100
SCORE_FAR = 150

# Game states
STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_FIRING = "firing"
STATE_GAME_OVER = "game_over"
STATE_VICTORY = "victory"

# UI Panel dimensions
FIRE_CONTROL_PANEL_WIDTH = 250
FIRE_CONTROL_PANEL_HEIGHT = 150
AMMO_PANEL_WIDTH = 200
AMMO_PANEL_HEIGHT = 120

# Map view settings
MAP_OVERLAY_ALPHA = 230
MAP_GRID_COLOR = (100, 100, 100)
MAP_LINE_COLOR = (150, 150, 150)
