import pygame
from settings import *
from snake import Snake
from food import Food

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

snake = Snake()
food = Food()

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            snake.controls(event)

    snake.move()

    # Collision with food
    if snake.x == food.x and snake.y == food.y:
        food.generate()
        snake.length += 1

    # Border collision
    if snake.x < 0 or snake.x >= WIDTH:
        running = False

    if snake.y < 0 or snake.y >= HEIGHT:
        running = False

    screen.fill(BLACK)

    snake.draw(screen)
    food.draw(screen)

    pygame.display.update()

    clock.tick(SPEED)

pygame.quit()