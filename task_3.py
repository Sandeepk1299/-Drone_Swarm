import pygame
import random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

NUM_DRONES = 15
SEPARATION_RADIUS = 50
SEPARATION_STRENGTH = 0.05
MAX_SPEED = 4

# Drone Class
class Drone:
    def __init__(self):
        self.pos = pygame.math.Vector2(random.randint(0, WIDTH), random.randint(0, HEIGHT))
        self.vel = pygame.math.Vector2(random.uniform(-2, 2), random.uniform(-2, 2))
        self.color = (0, 255, 0)
        self.size = 12

    def update(self, drones):
        steering = pygame.math.Vector2(0, 0)
        for other in drones:
            if other is self:
                continue
            distance = self.pos.distance_to(other.pos)
            if 0 < distance < SEPARATION_RADIUS:
                diff = self.pos - other.pos
                diff /= distance
                steering += diff

        self.vel += steering * SEPARATION_STRENGTH

        #Limit Speed
        if self.vel.length() > MAX_SPEED:
            self.vel = self.vel.normalize() * MAX_SPEED

        self.pos += self.vel


        if self.pos.x < 0: self.pos.x = WIDTH
        if self.pos.x > WIDTH: self.pos.x = 0
        if self.pos.y < 0: self.pos.y = HEIGHT
        if self.pos.y > HEIGHT: self.pos.y = 0

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.pos.x), int(self.pos.y)), self.size)

#Create Swarm
drones = [Drone() for _ in range(NUM_DRONES)]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for drone in drones:
        drone.update(drones)

    screen.fill((0, 0, 0))
    for drone in drones:
        drone.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()


