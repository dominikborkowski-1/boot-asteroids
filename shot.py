from circleshape import CircleShape

from constants import *

import pygame

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.x = x
        self.y = y
        self.radius = SHOT_RADIUS
    def draw(self, screen):
        color = 'white'
        pygame.draw.circle(screen, color, self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt