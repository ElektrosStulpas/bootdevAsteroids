from circleshape import CircleShape
from constants import *
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            angle = random.uniform(20, 50)
            neg_velocity = self.velocity.rotate(-angle)
            pos_velocity = self.velocity.rotate(angle)

            new_radius = self.radius - ASTEROID_MIN_RADIUS

            first_ast = Asteroid(self.position.x, self.position.y, new_radius)
            second_ast = Asteroid(self.position.x, self.position.y, new_radius)

            first_ast.velocity = neg_velocity * 1.2
            second_ast.velocity = pos_velocity * 1.2