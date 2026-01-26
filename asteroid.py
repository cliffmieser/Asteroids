from circleshape import CircleShape
from constants import * 
import pygame
import random 
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen): 
        pygame.draw.circle(screen, (255,255,255), self.position, self.radius, LINE_WIDTH)

    def update(self, dt): 
        self.position += self.velocity * dt 

    def split(self): 
        # Split asteroid into smaller pieces 
        self.kill() # Remove current asteroid
        if self.radius <= ASTEROID_MIN_RADIUS: 
            return # small asteroid do not split further
        else: 
            log_event("asteroid_split") 
            randangle = random.uniform(20, 50) 
            vec1 = pygame.math.Vector2.rotate(self.velocity, randangle)
            vec2 =  pygame.math.Vector2.rotate(-self.velocity, randangle)
            newRad = self.radius - ASTEROID_MIN_RADIUS  
            
            ast1 = Asteroid(self.position.x, self.position.y, newRad)
            ast2 = Asteroid(self.position.x, self.position.y, newRad) 

            ast1.velocity = vec1 * 1.2 
            ast2.velocity = vec2 

