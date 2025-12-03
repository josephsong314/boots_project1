import pygame
from circleshape import CircleShape
import random
from logger import log_event
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # 1. Remove this asteroid
        self.kill()

        # 2. If too small, stop splitting
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # 3. Log the split event
        log_event("asteroid_split")

        # 4. Random angle between 20° and 50°
        angle = random.uniform(20, 50)

        # 5. Create rotated vectors
        vec1 = self.velocity.rotate(angle)
        vec2 = self.velocity.rotate(-angle)

        # 6. New radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # 7. First new asteroid
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = vec1 * 1.2

        # 8. Second new asteroid
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = vec2 * 1.2


   