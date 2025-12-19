from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_KINDS, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS, ASTEROID_SPAWN_RATE_SECONDS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
        
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            ang = random.uniform(20, 50)
            a = self.velocity.rotate(ang)
            b = self.velocity.rotate(-ang)
            new_r = self.radius - ASTEROID_MIN_RADIUS
            ast1 = Asteroid(self.position.x, self.position.y, new_r)
            ast2 = Asteroid(self.position.x, self.position.y, new_r)
            ast1.velocity = a * 1.2
            ast2.velocity = b * 1.2


