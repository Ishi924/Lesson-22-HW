import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Color Change Event")

# Clock
clock = pygame.time.Clock()

# Define colors
COLOR_LIST = [
    (255, 0, 0),     # Red
    (0, 255, 0),     # Green
    (0, 0, 255),     # Blue
    (255, 255, 0),   # Yellow
    (255, 0, 255),   # Magenta
    (0, 255, 255),   # Cyan
    (255, 165, 0),   # Orange
    (128, 0, 128)    # Purple
]

# Create two sprite rectangles
sprite1 = pygame.Rect(150, 200, 100, 100)
sprite2 = pygame.Rect(550, 200, 100, 100)

# Set initial colors
sprite1_color = random.choice(COLOR_LIST)
sprite2_color = random.choice(COLOR_LIST)

# Create a custom event for color change
CHANGE_COLOR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR_EVENT, 2000)  # Trigger every 2 seconds

# Main game loop
running = True
while running:
    screen.fill((255, 255, 255))  # White background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Custom color change event
        if event.type == CHANGE_COLOR_EVENT:
            sprite1_color = random.choice(COLOR_LIST)
            sprite2_color = random.choice(COLOR_LIST)

    # Draw sprites with current colors
    pygame.draw.rect(screen, sprite1_color, sprite1)
    pygame.draw.rect(screen, sprite2_color, sprite2)

    # Update screen
    pygame.display.flip()

    # Frame rate
    clock.tick(60)

pygame.quit()
sys.exit()
