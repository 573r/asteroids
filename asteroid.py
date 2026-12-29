from random import uniform

import pygame

import circleshape
import constants
from logger import log_event


class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(
            screen, "white", self.position, self.radius, constants.LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = uniform(20.0, 50.0)
        new_asteroid1_vector = self.velocity.rotate(angle)
        new_asteroid2_vector = self.velocity.rotate(-angle)
        new_asteroid_radius = self.radius - constants.ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
        asteroid1.velocity = new_asteroid1_vector * 1.2
        asteroid2.velocity = new_asteroid2_vector * 1.2
