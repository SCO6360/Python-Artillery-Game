"""
Target class - represents targets on the battlefield
"""
import pygame
import random
from constants import *


class Target:
    def __init__(self, x, y, points, grid_coord):
        self.x = x
        self.y = y
        self.points = points
        self.grid_coord = grid_coord  # e.g., "A1", "C5"
        self.destroyed = False
        self.radius = TARGET_RADIUS
        
    def draw(self, screen, camera_x, camera_y):
        """Draw the target"""
        if self.destroyed:
            return
        
        # Convert world to screen coordinates
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)
        
        # Only draw if visible on screen
        if -50 < screen_y < SCREEN_HEIGHT + 50 and -50 < screen_x < SCREEN_WIDTH + 50:
            # Draw target - concentric circles
            pygame.draw.circle(screen, COLOR_RED, (screen_x, screen_y), self.radius)
            pygame.draw.circle(screen, COLOR_WHITE, (screen_x, screen_y), int(self.radius * 0.7))
            pygame.draw.circle(screen, COLOR_RED, (screen_x, screen_y), int(self.radius * 0.4))
            
            # Draw small indicator showing it's a target
            pygame.draw.circle(screen, COLOR_BLACK, (screen_x, screen_y), self.radius, 2)
    
    def check_collision(self, projectile_x, projectile_y, projectile_radius):
        """Check if a projectile hits this target"""
        if self.destroyed:
            return False
        
        dx = self.x - projectile_x
        dy = self.y - projectile_y
        distance = (dx*dx + dy*dy) ** 0.5
        return distance <= (self.radius + projectile_radius)
    
    def destroy(self):
        """Mark target as destroyed"""
        self.destroyed = True
    
    def get_position(self):
        """Return target position"""
        return (self.x, self.y)


def generate_targets():
    """
    Generate targets at various ranges across the battlefield.
    Returns a list of Target objects.
    """
    import math
    from constants import CANNON_X, CANNON_Y
    
    targets = []
    target_id = 1
    
    # Define zones based on charge ranges
    # Cannon at y=1520 (bottom of extended battlefield)
    # Extended battlefield is 1600px tall (0 to 1600)
    # 1 pixel ≈ 1 meter, max range = 1400m
    # ±25° fire direction fan means targets spread horizontally
    # Horizontal spread = tan(25°) * range_distance
    
    # Close range targets (Charge 1 zone) - 200m to 450m (y = 1150 to 1400)
    for i in range(NUM_TARGETS_CLOSE):
        y = random.randint(1150, 1400)
        range_from_cannon = CANNON_Y - y  # Distance downrange
        
        # Max horizontal deviation at this range
        max_x_deviation = math.tan(math.radians(25)) * range_from_cannon
        
        # Random position within fan
        x = CANNON_X + random.randint(int(-max_x_deviation), int(max_x_deviation))
        x = max(50, min(SCREEN_WIDTH - 50, x))  # Keep on screen
        
        grid_coord = position_to_grid(x, y)
        targets.append(Target(x, y, SCORE_CLOSE, grid_coord))
        target_id += 1
    
    # Mid range targets (Charge 2 zone) - 450m to 750m (y = 850 to 1150)
    for i in range(NUM_TARGETS_MID):
        y = random.randint(850, 1150)
        range_from_cannon = CANNON_Y - y
        
        max_x_deviation = math.tan(math.radians(25)) * range_from_cannon
        x = CANNON_X + random.randint(int(-max_x_deviation), int(max_x_deviation))
        x = max(50, min(SCREEN_WIDTH - 50, x))
        
        grid_coord = position_to_grid(x, y)
        targets.append(Target(x, y, SCORE_MID, grid_coord))
        target_id += 1
    
    # Long range targets (Charge 3 zone) - 750m to 1050m (y = 550 to 850)
    for i in range(NUM_TARGETS_MID // 2):  # Fewer long-range targets
        y = random.randint(550, 850)
        range_from_cannon = CANNON_Y - y
        
        max_x_deviation = math.tan(math.radians(25)) * range_from_cannon
        x = CANNON_X + random.randint(int(-max_x_deviation), int(max_x_deviation))
        x = max(50, min(SCREEN_WIDTH - 50, x))
        
        grid_coord = position_to_grid(x, y)
        targets.append(Target(x, y, SCORE_FAR, grid_coord))
        target_id += 1
    
    # Max range targets (Charge 4 zone) - 1050m to 1400m (y = 200 to 550)
    for i in range(NUM_TARGETS_FAR):
        y = random.randint(200, 550)
        range_from_cannon = CANNON_Y - y
        
        max_x_deviation = math.tan(math.radians(25)) * range_from_cannon
        x = CANNON_X + random.randint(int(-max_x_deviation), int(max_x_deviation))
        x = max(50, min(SCREEN_WIDTH - 50, x))
        
        grid_coord = position_to_grid(x, y)
        targets.append(Target(x, y, SCORE_FAR * 2, grid_coord))  # Double points for max range
        target_id += 1
    
    return targets


def position_to_grid(x, y):
    """
    Convert screen position to grid coordinate (e.g., A1, C5).
    Grid spans the battlefield area.
    """
    # Calculate grid cell size
    grid_cell_width = SCREEN_WIDTH / GRID_COLS
    grid_cell_height = (SCREEN_HEIGHT - 100) / GRID_ROWS  # Leave space for cannon at bottom
    
    # Calculate grid indices
    col = int(x / grid_cell_width)
    row = int(y / grid_cell_height)
    
    # Clamp to valid range
    col = max(0, min(GRID_COLS - 1, col))
    row = max(0, min(GRID_ROWS - 1, row))
    
    # Convert to grid coordinate (A-J, 1-10)
    letter = GRID_LETTERS[col]
    number = row + 1
    
    return f"{letter}{number}"


def grid_to_position(grid_coord):
    """
    Convert grid coordinate (e.g., "A1") to approximate screen position.
    Returns (x, y) tuple of the center of that grid cell.
    """
    if len(grid_coord) < 2:
        return (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    
    letter = grid_coord[0].upper()
    try:
        number = int(grid_coord[1:])
    except:
        return (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    
    # Find column index
    if letter not in GRID_LETTERS:
        return (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    col = GRID_LETTERS.index(letter)
    
    # Validate number
    if number < 1 or number > GRID_ROWS:
        return (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    row = number - 1
    
    # Calculate cell size
    grid_cell_width = SCREEN_WIDTH / GRID_COLS
    grid_cell_height = (SCREEN_HEIGHT - 100) / GRID_ROWS
    
    # Calculate center position
    x = col * grid_cell_width + grid_cell_width / 2
    y = row * grid_cell_height + grid_cell_height / 2
    
    return (int(x), int(y))
