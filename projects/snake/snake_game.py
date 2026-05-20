# Snake Game in Python
# This is a simple implementation of the classic Snake game.

import pygame
import time
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Snake Game')

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Snake block size and speed
BLOCK_SIZE = 20
SNAKE_SPEED = 15

# Initial snake position and movement
snake_x = SCREEN_WIDTH // 2
snake_y = SCREEN_HEIGHT // 2
snake = [(snake_x, snake_y)]
direction = (0, 0) # Initial direction: stopped

# Food position
food_x = round(random.randrange(0, SCREEN_WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
food_y = round(random.randrange(0, SCREEN_HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE

clock = None
running = True

def draw_snake(surface, snake):
    for x, y in snake:
        pygame.draw.rect(surface, GREEN, [x, y, BLOCK_SIZE, BLOCK_SIZE])

def display_score(surface, score):
    font_style = pygame.font.SysFont("bahnschrift", 25)
    score_font = pygame.font.SysFont("comicsansms", 30)
    value = font_style.render("Score: " + str(score), True, WHITE)
    surface.blit(value, [10, 10])

def gameLoop():
    global snake_x, snake_y, direction, food_x, food_y, clock, running

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and direction != (1, 0):
                    direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                    direction = (1, 0)
                elif event.key == pygame.K_UP and direction != (0, 1):
                    direction = (0, -1)
                elif event.key == pygame.K_DOWN and direction != (0, -1):
                    direction = (0, 1)

        # Update snake position
        snake_x += direction[0] * BLOCK_SIZE
        snake_y += direction[1] * BLOCK_SIZE

        # Check for boundary collision
        if snake_x >= SCREEN_WIDTH or snake_x < 0 or snake_y >= SCREEN_HEIGHT or snake_y < 0:
            running = False

        # Draw everything
        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, [food_x, food_y, BLOCK_SIZE, BLOCK_SIZE])
        draw_snake(screen, snake)
        display_score(screen, 0) # Score not implemented in this basic version

        pygame.display.update()

        # Check for food collision
        if snake_x == food_x and snake_y == food_y:
            # Move food to a new random location
            food_x = round(random.randrange(0, SCREEN_WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
            food_y = round(random.randrange(0, SCREEN_HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
            # Snake grows (don't pop the tail)
            snake.append((snake_x, snake_y))

        pygame.display.flip()
        pygame.time.Clock().tick(SNAKE_SPEED)

    pygame.quit()

if __name__ == "__main__":
    gameLoop()