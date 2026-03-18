"""
UI module - handles all user interface elements
"""
import pygame
from constants import *


class UI:
    def __init__(self):
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        self.map_view_active = False
        
        # Button rectangles for click detection
        self.he_button_rect = None
        self.smoke_button_rect = None
        
    def draw_fire_control_panel(self, screen, cannon):
        """Draw the fire control panel in bottom-right corner"""
        panel_x = SCREEN_WIDTH - FIRE_CONTROL_PANEL_WIDTH - 10
        panel_y = SCREEN_HEIGHT - FIRE_CONTROL_PANEL_HEIGHT - 10
        
        # Draw panel background
        panel_surface = pygame.Surface((FIRE_CONTROL_PANEL_WIDTH, FIRE_CONTROL_PANEL_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(panel_surface, COLOR_UI_BG, 
                        (0, 0, FIRE_CONTROL_PANEL_WIDTH, FIRE_CONTROL_PANEL_HEIGHT),
                        border_radius=10)
        pygame.draw.rect(panel_surface, COLOR_UI_HIGHLIGHT, 
                        (0, 0, FIRE_CONTROL_PANEL_WIDTH, FIRE_CONTROL_PANEL_HEIGHT),
                        2, border_radius=10)
        screen.blit(panel_surface, (panel_x, panel_y))
        
        # Draw title
        title = self.font_small.render("FIRE CONTROL", True, COLOR_UI_HIGHLIGHT)
        screen.blit(title, (panel_x + 10, panel_y + 5))
        
        # Draw direction
        direction_text = f"Direction: {cannon.direction:+.0f}°"
        direction_surface = self.font_small.render(direction_text, True, COLOR_UI_TEXT)
        screen.blit(direction_surface, (panel_x + 10, panel_y + 35))
        
        # Draw angle
        angle_text = f"Angle: {cannon.angle:.0f}°"
        angle_surface = self.font_small.render(angle_text, True, COLOR_UI_TEXT)
        screen.blit(angle_surface, (panel_x + 10, panel_y + 60))
        
        # Draw charge with color indicator
        charge_color = CHARGES[cannon.charge]["color"]
        charge_text = f"Charge: {cannon.charge}"
        charge_surface = self.font_medium.render(charge_text, True, charge_color)
        screen.blit(charge_surface, (panel_x + 10, panel_y + 90))
        
        # Draw charge indicator boxes
        box_size = 20
        box_y = panel_y + 95
        for i in range(1, 5):
            box_x = panel_x + 140 + (i - 1) * (box_size + 5)
            if i == cannon.charge:
                pygame.draw.rect(screen, CHARGES[i]["color"], 
                               (box_x, box_y, box_size, box_size))
                pygame.draw.rect(screen, COLOR_WHITE, 
                               (box_x, box_y, box_size, box_size), 2)
            else:
                pygame.draw.rect(screen, COLOR_DARK_GRAY, 
                               (box_x, box_y, box_size, box_size))
                pygame.draw.rect(screen, COLOR_GRAY, 
                               (box_x, box_y, box_size, box_size), 1)
            
            # Draw charge number
            num_text = self.font_small.render(str(i), True, COLOR_WHITE)
            num_rect = num_text.get_rect(center=(box_x + box_size // 2, box_y + box_size // 2))
            screen.blit(num_text, num_rect)
    
    def draw_ammo_panel(self, screen, cannon, he_shells, smoke_shells):
        """Draw the ammunition panel in bottom-left corner"""
        panel_x = 10
        panel_y = SCREEN_HEIGHT - AMMO_PANEL_HEIGHT - 10
        
        # Draw panel background
        panel_surface = pygame.Surface((AMMO_PANEL_WIDTH, AMMO_PANEL_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(panel_surface, COLOR_UI_BG, 
                        (0, 0, AMMO_PANEL_WIDTH, AMMO_PANEL_HEIGHT),
                        border_radius=10)
        pygame.draw.rect(panel_surface, COLOR_UI_HIGHLIGHT, 
                        (0, 0, AMMO_PANEL_WIDTH, AMMO_PANEL_HEIGHT),
                        2, border_radius=10)
        screen.blit(panel_surface, (panel_x, panel_y))
        
        # Draw title
        title = self.font_small.render("AMMUNITION", True, COLOR_UI_HIGHLIGHT)
        screen.blit(title, (panel_x + 10, panel_y + 5))
        
        # Draw HE and Smoke shells separately
        he_text = f"HE: {he_shells}"
        he_surface = self.font_small.render(he_text, True, COLOR_HE_COLOR)
        screen.blit(he_surface, (panel_x + 10, panel_y + 35))
        
        smoke_text = f"Smoke: {smoke_shells}"
        smoke_surface = self.font_small.render(smoke_text, True, COLOR_SMOKE_COLOR)
        screen.blit(smoke_surface, (panel_x + 10, panel_y + 55))
        
        # Draw ammo type selector
        ammo_y = panel_y + 65
        
        # Store button rectangles for click detection
        self.he_button_rect = pygame.Rect(panel_x + 10, ammo_y, 80, 30)
        self.smoke_button_rect = pygame.Rect(panel_x + 100, ammo_y, 80, 30)
        
        # Check if mouse is hovering over buttons for visual feedback
        mouse_pos = pygame.mouse.get_pos()
        he_hover = self.he_button_rect.collidepoint(mouse_pos)
        smoke_hover = self.smoke_button_rect.collidepoint(mouse_pos)
        
        # HE box
        he_color = COLOR_HE_COLOR if cannon.ammo_type == AMMO_HE else COLOR_DARK_GRAY
        he_border_color = COLOR_WHITE if cannon.ammo_type == AMMO_HE else COLOR_GRAY
        he_border_width = 3 if he_hover else 2  # Thicker border on hover
        pygame.draw.rect(screen, he_color, self.he_button_rect)
        pygame.draw.rect(screen, he_border_color, self.he_button_rect, he_border_width)
        he_text = self.font_small.render("HE", True, COLOR_WHITE)
        he_rect = he_text.get_rect(center=(panel_x + 50, ammo_y + 15))
        screen.blit(he_text, he_rect)
        
        # Smoke box
        smoke_color = COLOR_SMOKE_COLOR if cannon.ammo_type == AMMO_SMOKE else COLOR_DARK_GRAY
        smoke_border_color = COLOR_WHITE if cannon.ammo_type == AMMO_SMOKE else COLOR_GRAY
        smoke_border_width = 3 if smoke_hover else 2  # Thicker border on hover
        pygame.draw.rect(screen, smoke_color, self.smoke_button_rect)
        pygame.draw.rect(screen, smoke_border_color, self.smoke_button_rect, smoke_border_width)
        smoke_text = self.font_small.render("SMOKE", True, COLOR_BLACK if cannon.ammo_type == AMMO_SMOKE else COLOR_WHITE)
        smoke_rect = smoke_text.get_rect(center=(panel_x + 140, ammo_y + 15))
        screen.blit(smoke_text, smoke_rect)
    
    def draw_score_panel(self, screen, score, targets_remaining, targets_total):
        """Draw score and target info at top of screen"""
        # Score
        score_text = f"SCORE: {score}"
        score_surface = self.font_medium.render(score_text, True, COLOR_UI_HIGHLIGHT)
        screen.blit(score_surface, (20, 20))
        
        # Targets remaining
        targets_text = f"TARGETS: {targets_remaining}/{targets_total}"
        targets_surface = self.font_medium.render(targets_text, True, COLOR_UI_TEXT)
        targets_rect = targets_surface.get_rect(topright=(SCREEN_WIDTH - 20, 20))
        screen.blit(targets_surface, targets_rect)
    
    def draw_instructions(self, screen):
        """Draw control instructions"""
        instructions = [
            "CONTROLS:",
            "Arrow Keys: Adjust Direction/Angle",
            "1-4: Select Charge",
            "TAB: Toggle HE/Smoke",
            "M: Map View",
            "SPACE: Fire"
        ]
        
        y = 70
        for line in instructions:
            text = self.font_small.render(line, True, COLOR_UI_TEXT)
            screen.blit(text, (20, y))
            y += 25
    
    def draw_map_view(self, screen, targets, impact_markers, cannon_pos):
        """Draw map overlay with grid and target coordinates"""
        # Create semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, MAP_OVERLAY_ALPHA))
        screen.blit(overlay, (0, 0))
        
        # Draw grid
        grid_cell_width = SCREEN_WIDTH / GRID_COLS
        grid_cell_height = (SCREEN_HEIGHT - 100) / GRID_ROWS
        
        # Draw vertical lines
        for col in range(GRID_COLS + 1):
            x = col * grid_cell_width
            pygame.draw.line(screen, MAP_LINE_COLOR, (x, 0), (x, SCREEN_HEIGHT - 100), 2)
            
            # Draw column labels
            if col < GRID_COLS:
                font = pygame.font.Font(None, 36)
                text = font.render(GRID_LETTERS[col], True, COLOR_WHITE)
                text_rect = text.get_rect(center=(x + grid_cell_width / 2, SCREEN_HEIGHT - 60))
                
                # Draw background for label
                bg_rect = text_rect.inflate(10, 10)
                pygame.draw.rect(screen, COLOR_DARK_GRAY, bg_rect, border_radius=5)
                screen.blit(text, text_rect)
        
        # Draw horizontal lines
        for row in range(GRID_ROWS + 1):
            y = row * grid_cell_height
            pygame.draw.line(screen, MAP_LINE_COLOR, (0, y), (SCREEN_WIDTH, y), 2)
            
            # Draw row labels
            if row < GRID_ROWS:
                font = pygame.font.Font(None, 36)
                text = font.render(str(row + 1), True, COLOR_WHITE)
                text_rect = text.get_rect(center=(30, y + grid_cell_height / 2))
                
                # Draw background for label
                bg_rect = text_rect.inflate(10, 10)
                pygame.draw.rect(screen, COLOR_DARK_GRAY, bg_rect, border_radius=5)
                screen.blit(text, text_rect)
        
        # Draw targets with coordinates
        for i, target in enumerate(targets):
            if not target.destroyed:
                x, y = target.get_position()
                
                # Draw target marker
                pygame.draw.circle(screen, COLOR_RED, (int(x), int(y)), 10)
                pygame.draw.circle(screen, COLOR_WHITE, (int(x), int(y)), 8)
                pygame.draw.circle(screen, COLOR_RED, (int(x), int(y)), 3)
                
                # Draw coordinate label
                coord_text = f"T{i+1}: {target.grid_coord}"
                coord_surface = self.font_small.render(coord_text, True, COLOR_WHITE)
                coord_rect = coord_surface.get_rect(center=(x, y - 25))
                
                # Draw background for label
                bg_rect = coord_rect.inflate(8, 4)
                pygame.draw.rect(screen, COLOR_DARK_GRAY, bg_rect, border_radius=3)
                screen.blit(coord_surface, coord_rect)
        
        # Draw impact markers
        for impact in impact_markers:
            x, y, ammo_type = impact
            if ammo_type == AMMO_HE:
                # HE impact - red X
                size = 8
                pygame.draw.line(screen, COLOR_RED, (x - size, y - size), (x + size, y + size), 3)
                pygame.draw.line(screen, COLOR_RED, (x - size, y + size), (x + size, y - size), 3)
            else:
                # Smoke impact - white circle
                pygame.draw.circle(screen, COLOR_WHITE, (int(x), int(y)), 6, 2)
        
        # Draw cannon position
        cx, cy = cannon_pos
        pygame.draw.circle(screen, COLOR_GREEN, (int(cx), int(cy)), 12)
        pygame.draw.circle(screen, COLOR_WHITE, (int(cx), int(cy)), 10, 2)
        
        # Draw title
        title = self.font_large.render("MAP VIEW - Press M to Close", True, COLOR_WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 30))
        bg_rect = title_rect.inflate(20, 10)
        pygame.draw.rect(screen, COLOR_DARK_GRAY, bg_rect, border_radius=10)
        screen.blit(title, title_rect)
    
    def draw_game_over(self, screen, score, victory=False):
        """Draw game over screen"""
        # Create overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0, 0))
        
        # Draw message
        if victory:
            message = "MISSION COMPLETE!"
            color = COLOR_GREEN
        else:
            message = "MISSION FAILED"
            color = COLOR_RED
        
        message_surface = self.font_large.render(message, True, color)
        message_rect = message_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        screen.blit(message_surface, message_rect)
        
        # Draw score
        score_text = f"Final Score: {score}"
        score_surface = self.font_medium.render(score_text, True, COLOR_WHITE)
        score_rect = score_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10))
        screen.blit(score_surface, score_rect)
        
        # Draw restart instruction
        restart_text = "Press R to Restart or ESC to Quit"
        restart_surface = self.font_small.render(restart_text, True, COLOR_UI_TEXT)
        restart_rect = restart_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        screen.blit(restart_surface, restart_rect)
    
    def toggle_map_view(self):
        """Toggle map view on/off"""
        self.map_view_active = not self.map_view_active
    
    def draw_scroll_arrows(self, screen, camera_x, camera_y, min_camera_x, max_camera_x, min_camera_y, max_camera_y):
        """Draw scroll navigation arrows"""
        arrow_color = (100, 150, 200, 200)  # Semi-transparent blue
        arrow_bg = (40, 40, 40, 150)  # Dark background
        
        # Top arrow (scroll up to see far targets)
        if camera_y > min_camera_y:
            top_center_x = SCREEN_WIDTH // 2
            top_center_y = 30
            
            # Draw background circle
            bg_surface = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(bg_surface, arrow_bg, (25, 25), 20)
            screen.blit(bg_surface, (top_center_x - 25, top_center_y - 25))
            
            # Draw up arrow triangle
            points = [
                (top_center_x, top_center_y - 10),
                (top_center_x - 10, top_center_y + 10),
                (top_center_x + 10, top_center_y + 10)
            ]
            pygame.draw.polygon(screen, arrow_color, points)
            pygame.draw.polygon(screen, (200, 200, 200), points, 2)
        
        # Bottom arrow (scroll down to see close range)
        if camera_y < max_camera_y:
            bottom_center_x = SCREEN_WIDTH // 2
            bottom_center_y = SCREEN_HEIGHT - 30
            
            # Draw background circle
            bg_surface = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(bg_surface, arrow_bg, (25, 25), 20)
            screen.blit(bg_surface, (bottom_center_x - 25, bottom_center_y - 25))
            
            # Draw down arrow triangle
            points = [
                (bottom_center_x, bottom_center_y + 10),
                (bottom_center_x - 10, bottom_center_y - 10),
                (bottom_center_x + 10, bottom_center_y - 10)
            ]
            pygame.draw.polygon(screen, arrow_color, points)
            pygame.draw.polygon(screen, (200, 200, 200), points, 2)
        
        # Left arrow (scroll left to see left targets)
        if camera_x > min_camera_x:
            left_center_x = 30
            left_center_y = SCREEN_HEIGHT // 2
            
            # Draw background circle
            bg_surface = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(bg_surface, arrow_bg, (25, 25), 20)
            screen.blit(bg_surface, (left_center_x - 25, left_center_y - 25))
            
            # Draw left arrow triangle
            points = [
                (left_center_x - 10, left_center_y),
                (left_center_x + 10, left_center_y - 10),
                (left_center_x + 10, left_center_y + 10)
            ]
            pygame.draw.polygon(screen, arrow_color, points)
            pygame.draw.polygon(screen, (200, 200, 200), points, 2)
        
        # Right arrow (scroll right to see right targets)
        if camera_x < max_camera_x:
            right_center_x = SCREEN_WIDTH - 30
            right_center_y = SCREEN_HEIGHT // 2
            
            # Draw background circle
            bg_surface = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(bg_surface, arrow_bg, (25, 25), 20)
            screen.blit(bg_surface, (right_center_x - 25, right_center_y - 25))
            
            # Draw right arrow triangle
            points = [
                (right_center_x + 10, right_center_y),
                (right_center_x - 10, right_center_y - 10),
                (right_center_x - 10, right_center_y + 10)
            ]
            pygame.draw.polygon(screen, arrow_color, points)
            pygame.draw.polygon(screen, (200, 200, 200), points, 2)
    
    def check_arrow_click(self, mouse_pos, camera_x, camera_y, min_camera_x, max_camera_x, min_camera_y, max_camera_y):
        """Check if a scroll arrow was clicked, return direction or None"""
        mx, my = mouse_pos
        
        # Top arrow (up)
        if camera_y > min_camera_y:
            top_x, top_y = SCREEN_WIDTH // 2, 30
            if (mx - top_x) ** 2 + (my - top_y) ** 2 < 20 ** 2:  # Circle radius check
                return 'up'
        
        # Bottom arrow (down)
        if camera_y < max_camera_y:
            bottom_x, bottom_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30
            if (mx - bottom_x) ** 2 + (my - bottom_y) ** 2 < 20 ** 2:
                return 'down'
        
        # Left arrow
        if camera_x > min_camera_x:
            left_x, left_y = 30, SCREEN_HEIGHT // 2
            if (mx - left_x) ** 2 + (my - left_y) ** 2 < 20 ** 2:
                return 'left'
        
        # Right arrow
        if camera_x < max_camera_x:
            right_x, right_y = SCREEN_WIDTH - 30, SCREEN_HEIGHT // 2
            if (mx - right_x) ** 2 + (my - right_y) ** 2 < 20 ** 2:
                return 'right'
        
        return None
    
    def is_map_view_active(self):
        """Check if map view is active"""
        return self.map_view_active
