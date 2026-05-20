import pygame
from settings import *

class Snake:

    def __init__(self):

        self.x = 100
        self.y = 100

        # Snake starts moving automatically
        self.x_change = BLOCK
        self.y_change = 0

        self.body = []
        self.length = 5

    def move(self):

        self.x += self.x_change
        self.y += self.y_change

        head = [self.x, self.y]
        self.body.append(head)

        if len(self.body) > self.length:
            del self.body[0]

    def draw(self, screen):

        for i, block in enumerate(self.body):

            color = (0, 255 - i * 10, 0)

            pygame.draw.rect(
                screen,
                color,
                (block[0], block[1], BLOCK, BLOCK),
                border_radius=5
            )

    def controls(self, event):

        if event.key == pygame.K_LEFT:
            self.x_change = -BLOCK
            self.y_change = 0

        elif event.key == pygame.K_RIGHT:
            self.x_change = BLOCK
            self.y_change = 0

        elif event.key == pygame.K_UP:
            self.y_change = -BLOCK
            self.x_change = 0

        elif event.key == pygame.K_DOWN:
            self.y_change = BLOCK
            self.x_change = 0