"""
Projectile class - represents fired shells (HE and Smoke)
"""
import pygame
import math
from constants import *


class Projectile:
    def __init__(self, x, y, vx, vy, ammo_type, max_flight_time):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.ammo_type = ammo_type
        self.active = True
        self.trail = []  # Store recent positions for trail effect
        self.max_trail_length = 15
        self.flight_time = 0  # Track how long shell has been flying
        self.max_flight_time = max_flight_time  # When to "land"
        
    def update(self, dt):
        """Update projectile position based on physics"""
        if not self.active:
            return
        
        # Track flight time
        self.flight_time += dt
        
        # Check if shell has reached max range (landed)
        if self.flight_time >= self.max_flight_time:
            self.active = False
            return
        
        # Store position for trail
        self.trail.append((int(self.x), int(self.y)))
        if len(self.trail) > self.max_trail_length:
            self.trail.pop(0)
        
        # Simulate slowdown at arc peak (visual effect)
        # Shell slows down in the middle of flight, speeds up at end
        progress = self.flight_time / self.max_flight_time  # 0.0 to 1.0
        # Create arc effect: slow in middle, fast at start/end
        speed_factor = 1.0 - 0.3 * math.sin(progress * math.pi)  # 1.0 -> 0.7 -> 1.0
        
        # Update position - straight line travel with speed variation
        self.x += self.vx * speed_factor * dt
        self.y += self.vy * speed_factor * dt
        
        # Check if projectile hits WORLD bounds (not screen bounds)
        if (self.x < 0 or self.x > SCREEN_WIDTH or 
            self.y < 0 or self.y > WORLD_HEIGHT):
            self.active = False
    
    def draw(self, screen, camera_x, camera_y):
        """Draw the projectile and its trail"""
        if not self.active:
            return
        
        # Convert world to screen coordinates
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)
        
        # Only draw if visible on screen
        if -50 < screen_y < SCREEN_HEIGHT + 50 and -50 < screen_x < SCREEN_WIDTH + 50:
            # Draw trail
            if len(self.trail) > 1:
                for i in range(len(self.trail) - 1):
                    alpha = int(255 * (i / len(self.trail)))
                    color = (*COLOR_YELLOW[:3], alpha) if self.ammo_type == AMMO_HE else (*COLOR_SMOKE_GRAY[:3], alpha)
                    start_x, start_y = self.trail[i]
                    end_x, end_y = self.trail[i + 1]
                    
                    # Apply camera viewport to trail
                    start_pos = (int(start_x - camera_x), int(start_y - camera_y))
                    end_pos = (int(end_x - camera_x), int(end_y - camera_y))
                    
                    # Draw trail segment
                    if i > 0:  # Skip first point to avoid very faint lines
                        pygame.draw.line(screen, COLOR_YELLOW if self.ammo_type == AMMO_HE else COLOR_SMOKE_GRAY,
                                       start_pos, end_pos, 2)
            
            # Draw projectile
            color = COLOR_RED if self.ammo_type == AMMO_HE else COLOR_SMOKE_GRAY
            pygame.draw.circle(screen, color, (screen_x, screen_y), PROJECTILE_RADIUS)
            pygame.draw.circle(screen, COLOR_YELLOW if self.ammo_type == AMMO_HE else COLOR_WHITE,
                              (screen_x, screen_y), PROJECTILE_RADIUS - 2)
    
    def get_position(self):
        """Return current position as tuple"""
        return (self.x, self.y)
    
    def check_collision(self, target_x, target_y, target_radius):
        """Check if projectile collides with a circular target"""
        dx = self.x - target_x
        dy = self.y - target_y
        distance = math.sqrt(dx*dx + dy*dy)
        return distance <= (PROJECTILE_RADIUS + target_radius)


class Explosion:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.time = 0
        self.duration = EXPLOSION_DURATION
        self.active = True
        
    def update(self, dt):
        """Update explosion animation"""
        self.time += dt
        if self.time >= self.duration:
            self.active = False
    
    def draw(self, screen, camera_x, camera_y):
        """Draw explosion effect"""
        if not self.active:
            return
        
        # Convert world to screen coordinates
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)
        
        # Only draw if visible
        if -100 < screen_y < SCREEN_HEIGHT + 100 and -100 < screen_x < SCREEN_WIDTH + 100:
            # Calculate current radius based on time
            progress = self.time / self.duration
            radius = int(EXPLOSION_MAX_RADIUS * (1 - progress * 0.5))  # Expands then shrinks slightly
            
            # Draw multiple circles for explosion effect
            # Outer ring
            pygame.draw.circle(screen, COLOR_ORANGE, (screen_x, screen_y), radius, 3)
            # Inner ring
            pygame.draw.circle(screen, COLOR_YELLOW, (screen_x, screen_y), int(radius * 0.7), 2)
            # Core
            if progress < 0.5:
                pygame.draw.circle(screen, COLOR_WHITE, (screen_x, screen_y), int(radius * 0.4))


class SmokeMarker:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.time = 0
        self.phase = "billowing"  # billowing, lingering, fading
        self.active = True
        self.radius = 0
        
    def update(self, dt):
        """Update smoke animation"""
        self.time += dt
        
        if self.phase == "billowing":
            # Expand smoke
            self.radius = SMOKE_MAX_RADIUS * (self.time / SMOKE_BILLOW_TIME)
            if self.time >= SMOKE_BILLOW_TIME:
                self.phase = "lingering"
                self.time = 0
        
        elif self.phase == "lingering":
            # Hold at max size
            self.radius = SMOKE_MAX_RADIUS
            if self.time >= SMOKE_LINGER_TIME:
                self.phase = "fading"
                self.time = 0
        
        elif self.phase == "fading":
            # Fade away
            fade_progress = self.time / SMOKE_FADE_TIME
            if fade_progress >= 1.0:
                self.active = False
    
    def draw(self, screen, camera_x, camera_y):
        """Draw smoke marker"""
        if not self.active or self.radius == 0:
            return
        
        # Convert world to screen coordinates
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)
        
        # Only draw if visible
        if -100 < screen_y < SCREEN_HEIGHT + 100 and -100 < screen_x < SCREEN_WIDTH + 100:
            # Calculate alpha based on phase
            alpha = 255
            if self.phase == "fading":
                fade_progress = self.time / SMOKE_FADE_TIME
                alpha = int(255 * (1 - fade_progress))
            elif self.phase == "billowing":
                alpha = int(255 * (self.time / SMOKE_BILLOW_TIME))
            
            alpha = max(0, min(255, alpha))
            
            # Create surface for smoke with transparency
            smoke_surface = pygame.Surface((int(self.radius * 2), int(self.radius * 2)), pygame.SRCALPHA)
            
            # Draw multiple circles for smoke effect
            center = (int(self.radius), int(self.radius))
            pygame.draw.circle(smoke_surface, (*COLOR_SMOKE_GRAY, alpha // 2), center, int(self.radius))
            pygame.draw.circle(smoke_surface, (*COLOR_LIGHT_GRAY, alpha // 3), center, int(self.radius * 0.7))
            pygame.draw.circle(smoke_surface, (*COLOR_WHITE, alpha // 4), center, int(self.radius * 0.4))
            
            # Blit to main screen
            screen.blit(smoke_surface, (int(screen_x - self.radius), int(screen_y - self.radius)))
    
    def is_visible(self):
        """Check if smoke marker is still visible"""
        return self.active and self.phase != "fading"


class Crater:
    """Permanent impact crater marking where shells landed"""
    def __init__(self, x, y, is_he=True):
        self.x = x
        self.y = y
        self.is_he = is_he  # HE craters are darker, smoke craters are lighter
        self.radius = 8 if is_he else 5
        
    def draw(self, screen, camera_x, camera_y):
        """Draw crater on the battlefield"""
        # Convert world to screen coordinates
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)
        
        # Only draw if visible
        if -50 < screen_y < SCREEN_HEIGHT + 50 and -50 < screen_x < SCREEN_WIDTH + 50:
            if self.is_he:
                # HE crater: dark brown with black center
                pygame.draw.circle(screen, COLOR_DARK_GRAY, (screen_x, screen_y), self.radius)
                pygame.draw.circle(screen, COLOR_BLACK, (screen_x, screen_y), self.radius - 2)
                # Add some debris marks
                for i in range(4):
                    offset_angle = i * 90
                    offset_x = int(self.radius * 1.3 * math.cos(math.radians(offset_angle)))
                    offset_y = int(self.radius * 1.3 * math.sin(math.radians(offset_angle)))
                    pygame.draw.circle(screen, COLOR_DARK_GRAY, 
                                     (screen_x + offset_x, screen_y + offset_y), 2)
            else:
                # Smoke marker: lighter, simpler
                pygame.draw.circle(screen, COLOR_GRAY, (screen_x, screen_y), self.radius)
                pygame.draw.circle(screen, COLOR_LIGHT_GRAY, (screen_x, screen_y), self.radius - 2)
