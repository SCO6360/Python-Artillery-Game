"""
Game class - main game logic and state management
"""
import pygame
from constants import *
from cannon import Cannon
from projectile import Projectile, Explosion, SmokeMarker, Crater
from target import Target, generate_targets
from terrain import Terrain
from ui import UI


class Game:
    def __init__(self):
        self.cannon = Cannon()
        self.terrain = Terrain()
        self.ui = UI()
        self.targets = generate_targets()
        self.projectile = None
        self.explosions = []
        self.smoke_markers = []
        self.craters = []  # Permanent crater markers
        self.impact_markers = []  # Store impact locations for map view
        self.score = 0
        self.he_shells_remaining = 15  # HE rounds
        self.smoke_shells_remaining = 30  # 2x smoke rounds
        self.state = STATE_PLAYING
        
        # Camera viewport system (top-left of viewport in world coordinates)
        # World: 0 to 1600px, Cannon at y=1520
        # Default view: y=720 to y=1520 (shows cannon at bottom + 200m ahead)
        self.camera_y = 720
        self.camera_x = 0  # Horizontal camera position (centered by default)
        self.camera_speed = 300  # pixels per second
        self.min_camera_y = 0  # Can scroll to see farthest targets
        self.max_camera_y = 800  # Can scroll down to see close range
        # Horizontal camera bounds (targets spread ±653px at max range)
        self.min_camera_x = -300  # Can pan left
        self.max_camera_x = 300   # Can pan right
        
    def world_to_screen(self, world_x, world_y):
        """Convert world coordinates to screen coordinates"""
        screen_x = world_x - self.camera_x  # Apply horizontal offset
        screen_y = world_y - self.camera_y  # Apply vertical offset
        return screen_x, screen_y
    
    def reset(self):
        """Reset game to initial state"""
        self.cannon = Cannon()
        self.terrain = Terrain()
        self.targets = generate_targets()
        self.projectile = None
        self.explosions = []
        self.smoke_markers = []
        self.craters = []
        self.impact_markers = []
        self.score = 0
        self.he_shells_remaining = 15
        self.smoke_shells_remaining = 30
        self.state = STATE_PLAYING
        self.camera_y = 720
        self.camera_x = 0
    
    def handle_input(self, events):
        """Handle player input"""
        for event in events:
            if event.type == pygame.KEYDOWN:
                # Charge selection (discrete action)
                if event.key == pygame.K_1:
                    self.cannon.set_charge(1)
                elif event.key == pygame.K_2:
                    self.cannon.set_charge(2)
                elif event.key == pygame.K_3:
                    self.cannon.set_charge(3)
                elif event.key == pygame.K_4:
                    self.cannon.set_charge(4)
                
                # Ammo type toggle
                elif event.key == pygame.K_TAB or event.key == pygame.K_x:
                    self.cannon.toggle_ammo_type()
                
                # Map view toggle
                elif event.key == pygame.K_m:
                    self.ui.toggle_map_view()
                
                # Fire
                elif event.key == pygame.K_SPACE:
                    if self.projectile is None:
                        self.fire()  # Fire method checks ammo internally
                
                # Restart (when game over)
                elif event.key == pygame.K_r:
                    if self.state in [STATE_GAME_OVER, STATE_VICTORY]:
                        self.reset()
            
            # Mouse click handling for ammo buttons and scroll arrows
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    mouse_pos = event.pos
                    
                    # Check scroll arrow clicks first
                    arrow_dir = self.ui.check_arrow_click(
                        mouse_pos, 
                        self.camera_x, self.camera_y,
                        self.min_camera_x, self.max_camera_x,
                        self.min_camera_y, self.max_camera_y
                    )
                    
                    if arrow_dir == 'up':
                        self.camera_y = max(self.min_camera_y, self.camera_y - 100)
                    elif arrow_dir == 'down':
                        self.camera_y = min(self.max_camera_y, self.camera_y + 100)
                    elif arrow_dir == 'left':
                        self.camera_x = max(self.min_camera_x, self.camera_x - 100)
                    elif arrow_dir == 'right':
                        self.camera_x = min(self.max_camera_x, self.camera_x + 100)
                    else:
                        # Check if clicked on ammo buttons
                        if hasattr(self.ui, 'he_button_rect') and self.ui.he_button_rect:
                            if self.ui.he_button_rect.collidepoint(mouse_pos):
                                self.cannon.ammo_type = AMMO_HE
                        if hasattr(self.ui, 'smoke_button_rect') and self.ui.smoke_button_rect:
                            if self.ui.smoke_button_rect.collidepoint(mouse_pos):
                                self.cannon.ammo_type = AMMO_SMOKE
    
    def fire(self):
        """Fire the cannon"""
        # Check appropriate ammo type
        if self.cannon.ammo_type == AMMO_HE:
            if self.he_shells_remaining <= 0:
                return
            self.he_shells_remaining -= 1
        else:  # AMMO_SMOKE
            if self.smoke_shells_remaining <= 0:
                return
            self.smoke_shells_remaining -= 1
        
        vx, vy, max_flight_time = self.cannon.get_firing_vector()
        # Projectile starts at cannon's world position (not screen position)
        self.projectile = Projectile(
            self.cannon.x, 
            self.cannon.y,  # This is world coordinates (1520)
            vx, 
            vy, 
            self.cannon.ammo_type,
            max_flight_time
        )
    
    def update(self, dt):
        """Update game state"""
        if self.state not in [STATE_PLAYING, STATE_FIRING]:
            return
        
        # Camera scrolling with WASD keys only (no mouse-edge scrolling)
        keys = pygame.key.get_pressed()
        
        # Vertical scrolling
        # Scroll up to see farther targets (decreasing camera_y shows higher world y)
        if keys[pygame.K_w]:
            self.camera_y = max(self.min_camera_y, self.camera_y - self.camera_speed * dt)
        # Scroll down to see closer range (increasing camera_y shows lower world y)
        elif keys[pygame.K_s]:
            self.camera_y = min(self.max_camera_y, self.camera_y + self.camera_speed * dt)
        
        # Horizontal scrolling
        # Scroll left to see left targets
        if keys[pygame.K_a]:
            self.camera_x = max(self.min_camera_x, self.camera_x - self.camera_speed * dt)
        # Scroll right to see right targets
        elif keys[pygame.K_d]:
            self.camera_x = min(self.max_camera_x, self.camera_x + self.camera_speed * dt)
        
        # Handle continuous arrow key input (hold to adjust)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.cannon.adjust_direction(-DIRECTION_STEP * dt * 60)  # Smooth continuous movement
        if keys[pygame.K_RIGHT]:
            self.cannon.adjust_direction(DIRECTION_STEP * dt * 60)
        if keys[pygame.K_UP]:
            self.cannon.adjust_angle(ANGLE_STEP * dt * 60)
        if keys[pygame.K_DOWN]:
            self.cannon.adjust_angle(-ANGLE_STEP * dt * 60)
        
        # Update projectile
        if self.projectile is not None:
            self.projectile.update(dt)
            
            # Check for collisions with targets (only HE rounds destroy targets)
            if self.projectile.active and self.projectile.ammo_type == AMMO_HE:
                px, py = self.projectile.get_position()
                for target in self.targets:
                    if not target.destroyed:
                        if target.check_collision(px, py, PROJECTILE_RADIUS):
                            # Hit!
                            target.destroy()
                            self.score += target.points
                            self.explosions.append(Explosion(px, py))
                            self.craters.append(Crater(px, py, is_he=True))
                            self.impact_markers.append((px, py, AMMO_HE))
                            self.projectile.active = False
                            break
            
            # Check if projectile hit ground (out of bounds or hit bottom)
            if not self.projectile.active:
                px, py = self.projectile.get_position()
                
                # Create appropriate effect
                if self.projectile.ammo_type == AMMO_HE:
                    self.explosions.append(Explosion(px, py))
                    self.craters.append(Crater(px, py, is_he=True))
                    self.impact_markers.append((px, py, AMMO_HE))
                else:  # AMMO_SMOKE
                    self.smoke_markers.append(SmokeMarker(px, py))
                    self.craters.append(Crater(px, py, is_he=False))
                    self.impact_markers.append((px, py, AMMO_SMOKE))
                
                self.projectile = None
        
        # Update explosions
        for explosion in self.explosions[:]:
            explosion.update(dt)
            if not explosion.active:
                self.explosions.remove(explosion)
        
        # Update smoke markers
        for smoke in self.smoke_markers[:]:
            smoke.update(dt)
            if not smoke.active:
                self.smoke_markers.remove(smoke)
        
        # Check win/lose conditions - ONLY HE rounds matter
        if self.he_shells_remaining == 0 and self.projectile is None:
            # Check if all targets destroyed
            all_destroyed = all(target.destroyed for target in self.targets)
            if all_destroyed:
                self.state = STATE_VICTORY
            else:
                self.state = STATE_GAME_OVER  # Ran out of HE before destroying all
        elif all(target.destroyed for target in self.targets):
            self.state = STATE_VICTORY
    
    def draw(self, screen):
        """Draw all game elements"""
        # Draw terrain (with camera viewport)
        self.terrain.draw(screen, self.camera_x, self.camera_y)
        
        # Draw craters (permanent impact markers)
        for crater in self.craters:
            crater.draw(screen, self.camera_x, self.camera_y)
        
        # Draw targets (with camera viewport)
        for target in self.targets:
            target.draw(screen, self.camera_x, self.camera_y)
        
        # Draw smoke markers (with camera viewport)
        for smoke in self.smoke_markers:
            smoke.draw(screen, self.camera_x, self.camera_y)
        
        # Draw explosions (with camera viewport)
        for explosion in self.explosions:
            explosion.draw(screen, self.camera_x, self.camera_y)
        
        # Draw projectile (with camera viewport)
        if self.projectile is not None:
            self.projectile.draw(screen, self.camera_x, self.camera_y)
        
        # Draw cannon (with camera viewport)
        self.cannon.draw(screen, self.camera_x, self.camera_y)
        
        # Draw UI
        targets_remaining = sum(1 for t in self.targets if not t.destroyed)
        self.ui.draw_score_panel(screen, self.score, targets_remaining, len(self.targets))
        self.ui.draw_fire_control_panel(screen, self.cannon)
        self.ui.draw_ammo_panel(screen, self.cannon, self.he_shells_remaining, self.smoke_shells_remaining)
        self.ui.draw_scroll_arrows(screen, self.camera_x, self.camera_y, 
                                   self.min_camera_x, self.max_camera_x, 
                                   self.min_camera_y, self.max_camera_y)
        
        # Draw instructions (small, on left side)
        # self.ui.draw_instructions(screen)  # Commented out to reduce clutter
        
        # Draw map view if active
        if self.ui.is_map_view_active():
            self.ui.draw_map_view(
                screen, 
                self.targets, 
                self.impact_markers,
                (self.cannon.x, self.cannon.y)
            )
        
        # Draw game over screen
        if self.state == STATE_GAME_OVER:
            self.ui.draw_game_over(screen, self.score, victory=False)
        elif self.state == STATE_VICTORY:
            self.ui.draw_game_over(screen, self.score, victory=True)
    
    def get_state(self):
        """Return current game state"""
        return self.state
