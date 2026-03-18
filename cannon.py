"""
Cannon class - represents the artillery piece
"""
import pygame
import math
from constants import *


class Cannon:
    def __init__(self):
        self.x = CANNON_X
        self.y = CANNON_Y
        self.direction = 0  # Azimuth in degrees (0 = straight ahead, - = left, + = right)
        self.angle = 45  # Elevation angle in degrees
        self.charge = 1  # Current charge level (1-4)
        self.ammo_type = AMMO_HE  # Current ammunition type
        
    def adjust_direction(self, delta):
        """Adjust the cannon direction (azimuth)"""
        self.direction = max(MIN_DIRECTION, min(MAX_DIRECTION, self.direction + delta))
    
    def adjust_angle(self, delta):
        """Adjust the elevation angle"""
        self.angle = max(MIN_ANGLE, min(MAX_ANGLE, self.angle + delta))
    
    def set_charge(self, charge):
        """Set the powder charge (1-4)"""
        if 1 <= charge <= 4:
            self.charge = charge
    
    def toggle_ammo_type(self):
        """Toggle between HE and Smoke ammunition"""
        if self.ammo_type == AMMO_HE:
            self.ammo_type = AMMO_SMOKE
        else:
            self.ammo_type = AMMO_HE
    
    def get_firing_vector(self):
        """
        Calculate velocity and flight time.
        Returns (vx, vy, max_flight_time)
        
        In top-down view:
        - Charge determines base range (main power selector)
        - Angle fine-tunes range within charge zone
        - Direction determines where shell travels
        - Shell travels in straight line until flight time expires
        """
        # Base velocity from charge
        velocity = CHARGES[self.charge]["velocity"]
        
        # Angle affects flight time (range fine-tuning)
        # Use ballistic physics: 45° gives maximum range
        angle_rad = math.radians(self.angle)
        # Parabolic curve peaking at 45°
        angle_deviation = abs(self.angle - 45)  # Distance from optimal
        angle_factor = 1.0 - (angle_deviation / 15.0) ** 2 * 0.3  # 0.7 to 1.0 range
        # 30°: 0.7, 45°: 1.0, 60°: 0.7
        
        # Calculate flight time based on charge and angle
        # Physics: 45° gives maximum range, lower/higher angles reduce range
        # Each charge reaches max of its zone at 45°, overlaps ensure full coverage
        base_flight_time = 1.6  # Base time in seconds
        charge_multiplier = 1.1 + self.charge * 0.3  # 1.4, 1.7, 2.0, 2.3
        angle_multiplier = 0.6 + angle_factor * 0.9  # 0.87 to 1.5 (30°: 0.93, 45°: 1.5, 60°: 0.93)
        
        max_flight_time = base_flight_time * charge_multiplier * angle_multiplier
        
        # Direction determines where shell travels in X-Y plane
        direction_rad = math.radians(self.direction)
        vx = velocity * math.sin(direction_rad)
        vy = -velocity * math.cos(direction_rad)  # Negative = up screen = down range
        
        return vx, vy, max_flight_time
    
    def draw(self, screen, camera_x, camera_y):
        """Draw the cannon on the screen"""
        # Convert world coordinates to screen coordinates
        screen_x = self.x - camera_x
        screen_y = self.y - camera_y
        
        # Only draw if visible on screen
        if -100 < screen_y < SCREEN_HEIGHT + 100 and -100 < screen_x < SCREEN_WIDTH + 100:
            # Draw cannon base (circle)
            pygame.draw.circle(screen, COLOR_DARK_GRAY, (int(screen_x), int(screen_y)), CANNON_SIZE)
            pygame.draw.circle(screen, COLOR_GRAY, (int(screen_x), int(screen_y)), CANNON_SIZE - 5)
            
            # Calculate barrel end position based on direction
            # In top-down view, the barrel points in the firing direction
            direction_rad = math.radians(self.direction)
            barrel_end_x = screen_x + CANNON_BARREL_LENGTH * math.sin(direction_rad)
            barrel_end_y = screen_y - CANNON_BARREL_LENGTH * math.cos(direction_rad)
            
            # Draw barrel
            pygame.draw.line(screen, COLOR_BLACK, 
                            (int(screen_x), int(screen_y)), 
                            (int(barrel_end_x), int(barrel_end_y)), 8)
            pygame.draw.line(screen, COLOR_GRAY, 
                            (int(screen_x), int(screen_y)), 
                            (int(barrel_end_x), int(barrel_end_y)), 5)
            
            # Draw direction indicator line (longer, showing where cannon points)
            indicator_length = 100
            indicator_end_x = screen_x + indicator_length * math.sin(direction_rad)
            indicator_end_y = screen_y - indicator_length * math.cos(direction_rad)
            
            # Color based on charge level
            charge_color = CHARGES[self.charge]["color"]
            pygame.draw.line(screen, charge_color, 
                            (int(screen_x), int(screen_y)), 
                            (int(indicator_end_x), int(indicator_end_y)), 2)
            
            # Draw small circle at end of indicator
            pygame.draw.circle(screen, charge_color, 
                              (int(indicator_end_x), int(indicator_end_y)), 5)
