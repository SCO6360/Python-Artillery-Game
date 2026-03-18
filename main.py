"""
Main entry point for the Artillery Game
"""
import pygame
import sys
from constants import *
from game import Game


def main():
    # Initialize Pygame
    pygame.init()
    
    # Create window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("WWI/WWII Artillery Game")
    
    # Create clock for framerate control
    clock = pygame.time.Clock()
    
    # Create game instance
    game = Game()
    
    # Main game loop
    running = True
    while running:
        # Calculate delta time
        dt = clock.tick(FPS) / 1000.0  # Convert to seconds
        
        # Handle events
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Handle game input
        game.handle_input(events)
        
        # Update game
        game.update(dt)
        
        # Draw everything
        game.draw(screen)
        
        # Update display
        pygame.display.flip()
    
    # Quit
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
