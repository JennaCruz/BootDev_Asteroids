import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")

            split_angle = random.uniform(20, 50)

            new_asteroid_vector_0 = self.velocity.rotate(split_angle)
            new_asteroid_vector_1 = self.velocity.rotate(-split_angle)

            new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS

            new_asteroid_0 = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_asteroid_radius)

            new_asteroid_0.velocity = new_asteroid_vector_0 * 1.2
            new_asteroid_1.velocity = new_asteroid_vector_1 * 1.2
