import pygame
import random
from settings import *

class Food:

    def __init__(self):
        self.generate()

    def generate(self):
        self.x = random.randrange(0, WIDTH - BLOCK, BLOCK)
        self.y = random.randrange(0, HEIGHT - BLOCK, BLOCK)

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            RED,
            (self.x, self.y, BLOCK, BLOCK)
        )