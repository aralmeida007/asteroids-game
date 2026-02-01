import pygame

from circleshape import CircleShape
from constants import SHOOT_RADIUS, LINE_WIDTH

class Shot(CircleShape):
    def __init__(self, position):
        super().__init__(position[0], position[1], SHOOT_RADIUS)
    
    #override draw
    def draw(self, screen):
        pygame.draw.circle(screen,"white", self.position, self.radius, LINE_WIDTH)

    #update
    def update(self, dt):
        travel_vector = pygame.Vector2(self.velocity * dt, self.velocity * dt)
        self.position += travel_vector