import pygame
import random

# Initialize pygame
pygame.init()

# Screen and block settings
width, height = 600, 400
block_size = 10
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("🐍 Snake Game with Real Shaped Obstacles")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
GRAY = (170, 170, 170)

# Fonts
font = pygame.font.SysFont(None, 30)
clock = pygame.time.Clock()
snake_speed = 15

# Functions
def draw_snake(snake_list):
    for x, y in snake_list:
        pygame.draw.rect(screen, GREEN, [x, y, block_size, block_size])

def draw_food(x, y):
    pygame.draw.rect(screen, RED, [x, y, block_size, block_size])

def draw_obstacles(obstacles):
    for x, y in obstacles:
        pygame.draw.rect(screen, GRAY, [x, y, block_size, block_size])

def display_message(msg, color):
    mesg = font.render(msg, True, color)
    screen.blit(mesg, [width / 6, height / 3])

def display_score(score):
    value = font.render("Score: " + str(score), True, WHITE)
    screen.blit(value, [10, 10])

def generate_food(snake, obstacles):
    while True:
        x = round(random.randrange(0, width - block_size) / 10.0) * 10.0
        y = round(random.randrange(0, height - block_size) / 10.0) * 10.0
        if [x, y] not in snake and [x, y] not in obstacles:
            return x, y

def generate_shaped_obstacles(count=7):
    shapes = []
    occupied = set()
    
    for _ in range(count):
        base_x = round(random.randrange(0, width - 5*block_size) / 10.0) * 10.0
        base_y = round(random.randrange(0, height - 5*block_size) / 10.0) * 10.0
        shape_type = random.choice(['L', 'T', '+', 'line_h', 'line_v', 'zigzag', 'corner'])

        new_blocks = []

        if shape_type == 'L':
            new_blocks = [[base_x, base_y], [base_x, base_y + block_size], [base_x, base_y + 2*block_size], [base_x + block_size, base_y + 2*block_size]]
        elif shape_type == 'T':
            new_blocks = [[base_x + block_size, base_y], [base_x, base_y + block_size], [base_x + block_size, base_y + block_size], [base_x + 2*block_size, base_y + block_size]]
        elif shape_type == '+':
            new_blocks = [[base_x + block_size, base_y], [base_x, base_y + block_size], [base_x + block_size, base_y + block_size], [base_x + 2*block_size, base_y + block_size], [base_x + block_size, base_y + 2*block_size]]
        elif shape_type == 'line_h':
            new_blocks = [[base_x + i * block_size, base_y] for i in range(5)]
        elif shape_type == 'line_v':
            new_blocks = [[base_x, base_y + i * block_size] for i in range(5)]
        elif shape_type == 'zigzag':
            new_blocks = [[base_x + i * block_size, base_y + (i % 2) * block_size] for i in range(4)]
        elif shape_type == 'corner':
            new_blocks = [[base_x, base_y], [base_x + block_size, base_y], [base_x, base_y + block_size]]

        # Ensure no overlap
        if all((x, y) not in occupied for x, y in new_blocks):
            for x, y in new_blocks:
                occupied.add((x, y))
            shapes.extend(new_blocks)
    
    return [[x, y] for x, y in occupied]

# Game loop
def game_loop():
    game_over = False
    game_close = False

    x = width / 2
    y = height / 2
    dx = 0
    dy = 0

    snake = []
    length = 1

    obstacles = generate_shaped_obstacles(12)
    food_x, food_y = generate_food(snake, obstacles)

    while not game_over:
        while game_close:
            screen.fill(BLUE)
            display_message("You Lost! Press Q to Quit or C to Restart", RED)
            display_score(length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -block_size
                    dy = 0
                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = block_size
                    dy = 0
                elif event.key == pygame.K_UP and dy == 0:
                    dy = -block_size
                    dx = 0
                elif event.key == pygame.K_DOWN and dy == 0:
                    dy = block_size
                    dx = 0

        # Update position
        x += dx
        y += dy

        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True

        screen.fill(BLACK)
        draw_food(food_x, food_y)

        snake.append([x, y])
        if len(snake) > length:
            del snake[0]

        if [x, y] in snake[:-1] or [x, y] in obstacles:
            game_close = True

        draw_obstacles(obstacles)
        draw_snake(snake)
        display_score(length - 1)
        pygame.display.update()

        if x == food_x and y == food_y:
            length += 1
            food_x, food_y = generate_food(snake + obstacles, obstacles)

        clock.tick(snake_speed)

    pygame.quit()
    quit()

# Run the game
game_loop()
