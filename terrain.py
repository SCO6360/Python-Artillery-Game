"""
Terrain class - renders the battlefield environment
"""
import pygame
import random
from constants import *


class Terrain:
    def __init__(self):
        # Generate static terrain elements
        self.craters = []
        self.texture_patches = []
        self.trees = []
        self.roads = []
        self.barbed_wire = []
        
        self.generate_craters()
        self.generate_texture_patches()
        self.generate_roads()
        self.generate_trees()
        self.generate_barbed_wire()
        
    def generate_craters(self):
        """Generate random craters for battlefield atmosphere"""
        num_craters = random.randint(30, 50)  # More craters for extended battlefield
        for _ in range(num_craters):
            x = random.randint(50, SCREEN_WIDTH - 50)
            y = random.randint(50, 1550)  # Extended to 1600px battlefield
            radius = random.randint(10, 30)
            self.craters.append((x, y, radius))
    
    def generate_texture_patches(self):
        """Generate static texture patches (fixes moving pattern issue)"""
        for i in range(100):  # More patches for extended battlefield
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, 1600)  # Extended to 1600px battlefield
            size = random.randint(20, 60)
            color_variation = random.randint(-10, 10)
            color = (
                max(0, min(255, COLOR_GROUND[0] + color_variation)),
                max(0, min(255, COLOR_GROUND[1] + color_variation)),
                max(0, min(255, COLOR_GROUND[2] + color_variation))
            )
            self.texture_patches.append((x, y, size, color))
    
    def generate_trees(self):
        """Generate dead/damaged trees for WWI atmosphere"""
        num_trees = random.randint(20, 30)  # More trees for extended battlefield
        for _ in range(num_trees):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(50, 1550)  # Extended to 1600px battlefield
            height = random.randint(30, 50)
            trunk_width = random.randint(4, 8)
            
            # Generate branch data statically (fixes moving pattern)
            num_branches = random.randint(2, 4)
            branches = []
            for i in range(num_branches):
                branch_y = y + height // 3 + i * (height // 6)
                branch_length = random.randint(10, 25)
                has_right_branch = random.random() > 0.3  # Some branches missing
                branches.append((branch_y, branch_length, has_right_branch))
            
            # Store: x, y, height, trunk_width, branches
            self.trees.append((x, y, height, trunk_width, branches))
    
    def generate_roads(self):
        """Generate muddy roads/paths across battlefield"""
        # Multiple horizontal roads for extended battlefield
        for i in range(3):  # 3 roads across different ranges
            road_y = random.randint(300 + i * 400, 700 + i * 400)
            self.roads.append(('horizontal', road_y, random.randint(40, 60)))
        
        # Optional diagonal road
        if random.random() > 0.3:
            start_x = random.randint(0, 200)
            start_y = random.randint(200, 600)
            end_x = random.randint(SCREEN_WIDTH - 200, SCREEN_WIDTH)
            end_y = random.randint(800, 1400)
            self.roads.append(('diagonal', (start_x, start_y, end_x, end_y), random.randint(30, 50)))
    
    def generate_barbed_wire(self):
        """Generate barbed wire obstacles"""
        num_wire_sections = random.randint(10, 15)  # More wire for extended battlefield
        for _ in range(num_wire_sections):
            start_x = random.randint(50, SCREEN_WIDTH - 200)
            y = random.randint(200, 1500)  # Extended to 1600px battlefield
            length = random.randint(80, 150)
            # Store: start_x, y, length
            self.barbed_wire.append((start_x, y, length))
    
    def draw(self, screen, camera_x, camera_y):
        """Draw the battlefield terrain"""
        # Fill background with ground color
        screen.fill(COLOR_GROUND)
        
        # Draw static texture patches (no more moving!)
        for patch in self.texture_patches:
            x, y, size, color = patch
            screen_x = int(x - camera_x)
            screen_y = int(y - camera_y)
            # Only draw if visible
            if -size < screen_y < SCREEN_HEIGHT + size and -size < screen_x < SCREEN_WIDTH + size:
                pygame.draw.circle(screen, color, (screen_x, screen_y), size)
        
        # Draw roads first (underneath everything)
        self.draw_roads(screen, camera_x, camera_y)
        
        # Draw craters
        for crater in self.craters:
            x, y, radius = crater
            screen_x = int(x - camera_x)
            screen_y = int(y - camera_y)
            if -radius < screen_y < SCREEN_HEIGHT + radius and -radius < screen_x < SCREEN_WIDTH + radius:
                pygame.draw.circle(screen, COLOR_CRATER, (screen_x, screen_y), radius)
                pygame.draw.circle(screen, COLOR_TRENCH, (screen_x, screen_y), radius, 2)
        
        # Draw barbed wire
        self.draw_barbed_wire(screen, camera_x, camera_y)
        
        # Draw trees
        self.draw_trees(screen, camera_x, camera_y)
        
        # Draw distance markers (horizontal lines) - extended to 1600px
        for i in range(1, 16):  # Extended from 8 to 16 for 1600px range
            y = 100 * i
            if y < 1600:  # Extended range
                screen_y = int(y - camera_y)
                # Only draw if visible on screen
                if -50 < screen_y < SCREEN_HEIGHT + 50:
                    # Draw dashed line
                    for x in range(0, SCREEN_WIDTH, 40):
                        pygame.draw.line(screen, COLOR_DARK_GRAY, 
                                       (x, screen_y), (x + 20, screen_y), 1)
                    
                    # Draw distance label
                    font = pygame.font.Font(None, 20)
                    distance = (16 - i) * 100  # Approximate distance in meters
                    text = font.render(f"{distance}m", True, COLOR_LIGHT_GRAY)
                    label_x = int(10 - camera_x)
                    if -200 < label_x < SCREEN_WIDTH + 200:  # Only draw if label visible
                        screen.blit(text, (label_x, screen_y - 10))
    
    def draw_roads(self, screen, camera_x, camera_y):
        """Draw muddy roads/paths"""
        road_color = (70, 55, 40)  # Darker muddy brown
        track_color = (60, 45, 30)  # Even darker for wheel tracks
        
        for road in self.roads:
            if road[0] == 'horizontal':
                _, y, width = road
                screen_y = int(y - camera_y)
                # Only draw if visible
                if -width < screen_y < SCREEN_HEIGHT + width:
                    # Draw main road (extends full width accounting for camera)
                    road_x = int(0 - camera_x)
                    pygame.draw.rect(screen, road_color, (road_x, screen_y - width//2, SCREEN_WIDTH + abs(int(camera_x)) * 2, width))
                    
                    # Add wheel tracks
                    track_offset = width // 4
                    for x in range(int(-camera_x - 100), SCREEN_WIDTH + int(-camera_x) + 100, 20):
                        screen_x = int(x - camera_x)
                        if -20 < screen_x < SCREEN_WIDTH + 20:
                            pygame.draw.line(screen, track_color, 
                                           (screen_x, screen_y - track_offset), (screen_x + 10, screen_y - track_offset), 3)
                            pygame.draw.line(screen, track_color, 
                                           (screen_x, screen_y + track_offset), (screen_x + 10, screen_y + track_offset), 3)
            
            elif road[0] == 'diagonal':
                _, coords, width = road
                start_x, start_y, end_x, end_y = coords
                # Convert to screen coordinates
                screen_start_x = int(start_x - camera_x)
                screen_start_y = int(start_y - camera_y)
                screen_end_x = int(end_x - camera_x)
                screen_end_y = int(end_y - camera_y)
                # Draw thicker line for road
                pygame.draw.line(screen, road_color, 
                               (screen_start_x, screen_start_y), 
                               (screen_end_x, screen_end_y), width)
    
    def draw_trees(self, screen, camera_x, camera_y):
        """Draw dead/damaged trees"""
        trunk_color = (60, 50, 40)  # Dark brown
        branch_color = (50, 60, 45)  # Dark dead green
        
        for tree in self.trees:
            x, y, height, trunk_width, branches = tree
            screen_x = int(x - camera_x)
            screen_y = int(y - camera_y)
            
            # Only draw if visible
            if -height < screen_y < SCREEN_HEIGHT + height and -50 < screen_x < SCREEN_WIDTH + 50:
                # Draw trunk
                trunk_rect = pygame.Rect(screen_x - trunk_width//2, screen_y, trunk_width, height)
                pygame.draw.rect(screen, trunk_color, trunk_rect)
                
                # Draw branches using stored data (no random calls!)
                for branch_y, branch_length, has_right_branch in branches:
                    screen_branch_y = int(branch_y - camera_y)
                    # Left branch
                    pygame.draw.line(screen, branch_color, 
                                   (screen_x, screen_branch_y), 
                                   (screen_x - branch_length, screen_branch_y - branch_length//2), 2)
                    
                    # Right branch (if it exists)
                    if has_right_branch:
                        pygame.draw.line(screen, branch_color, 
                                       (screen_x, screen_branch_y), 
                                       (screen_x + branch_length, screen_branch_y - branch_length//2), 2)
    
    def draw_barbed_wire(self, screen, camera_x, camera_y):
        """Draw barbed wire obstacles"""
        wire_color = (40, 40, 40)  # Dark gray/black
        post_color = (60, 50, 40)  # Wooden post color
        
        for wire in self.barbed_wire:
            start_x, y, length = wire
            end_x = start_x + length
            screen_y = int(y - camera_y)
            
            # Only draw if visible
            if -50 < screen_y < SCREEN_HEIGHT + 50:
                # Draw fence posts
                num_posts = length // 50
                for i in range(num_posts + 1):
                    post_x = start_x + i * 50
                    if post_x <= end_x:
                        screen_post_x = int(post_x - camera_x)
                        if -10 < screen_post_x < SCREEN_WIDTH + 10:
                            pygame.draw.rect(screen, post_color, (screen_post_x - 2, screen_y - 15, 4, 30))
                
                # Draw wire lines (multiple strands)
                for strand in range(3):
                    strand_y = screen_y - 10 + strand * 10
                    
                    # Draw zigzag wire
                    points = []
                    segments = length // 10
                    for seg in range(segments + 1):
                        seg_x = start_x + seg * 10
                        if seg_x <= end_x:
                            screen_seg_x = int(seg_x - camera_x)
                            # Zigzag effect
                            offset_y = 3 if seg % 2 == 0 else -3
                            points.append((screen_seg_x, strand_y + offset_y))
                    
                    if len(points) > 1:
                        pygame.draw.lines(screen, wire_color, False, points, 1)
                        
                        # Add barbs (small spikes)
                        for i in range(0, len(points), 3):
                            if i < len(points):
                                px, py = points[i]
                                # Draw small spike
                                pygame.draw.line(screen, wire_color, (px, py), (px - 3, py - 3), 1)
                                pygame.draw.line(screen, wire_color, (px, py), (px + 3, py - 3), 1)
    
    def draw_grid(self, screen, show_labels=True):
        """
        Draw grid overlay for map view.
        """
        # Calculate grid cell size
        grid_cell_width = SCREEN_WIDTH / GRID_COLS
        grid_cell_height = (SCREEN_HEIGHT - 100) / GRID_ROWS
        
        # Draw vertical lines
        for col in range(GRID_COLS + 1):
            x = col * grid_cell_width
            pygame.draw.line(screen, MAP_GRID_COLOR, 
                           (x, 0), (x, SCREEN_HEIGHT - 100), 1)
            
            # Draw column labels (A-J)
            if show_labels and col < GRID_COLS:
                font = pygame.font.Font(None, 24)
                text = font.render(GRID_LETTERS[col], True, COLOR_UI_TEXT)
                text_rect = text.get_rect(center=(x + grid_cell_width / 2, SCREEN_HEIGHT - 90))
                screen.blit(text, text_rect)
        
        # Draw horizontal lines
        for row in range(GRID_ROWS + 1):
            y = row * grid_cell_height
            pygame.draw.line(screen, MAP_GRID_COLOR, 
                           (0, y), (SCREEN_WIDTH, y), 1)
            
            # Draw row labels (1-10)
            if show_labels and row < GRID_ROWS:
                font = pygame.font.Font(None, 24)
                text = font.render(str(row + 1), True, COLOR_UI_TEXT)
                text_rect = text.get_rect(center=(20, y + grid_cell_height / 2))
                screen.blit(text, text_rect)
    
    def draw_charge_zones(self, screen):
        """Draw visual indicators for charge zones"""
        # These are approximate zones shown as colored overlays
        zones = [
            (50, 250, CHARGES[4]["color"], "Charge 4"),     # Far
            (250, 500, CHARGES[3]["color"], "Charge 2-3"),  # Mid
            (550, 680, CHARGES[1]["color"], "Charge 1")     # Close
        ]
        
        for y_start, y_end, color, label in zones:
            # Draw semi-transparent zone indicator on the right side
            width = 100
            x = SCREEN_WIDTH - width - 10
            height = y_end - y_start
            
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            surface.fill((*color, 30))
            screen.blit(surface, (x, y_start))
            
            # Draw zone label
            font = pygame.font.Font(None, 18)
            text = font.render(label, True, color)
            text_rect = text.get_rect(center=(x + width // 2, y_start + height // 2))
            screen.blit(text, text_rect)
