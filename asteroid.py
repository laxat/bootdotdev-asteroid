import random
from locale import ABDAY_1

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            vel1 = pygame.Vector2(self.velocity[0], self.velocity[1]).rotate(angle)
            vel2 = pygame.Vector2(self.velocity[0], self.velocity[1]).rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            a1 = Asteroid(self.position[0], self.position[1], new_radius)
            a1.velocity = vel1 * 1.2
            a2 = Asteroid(self.position[0], self.position[1], new_radius)
            a2.velocity = vel2 * 1.2
