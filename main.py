import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from asteroid import Asteroid
from shot import Shot
from logger import log_state, log_event
from asteroidfield import AsteroidField
import sys

def main():
    print(f'Starting Asteroids with pygame version: {pygame.version.ver}')
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')
    pygame.init()
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    astf = AsteroidField()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
             if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        player1.limit -= dt
        for i in asteroids:
            if i.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for x in shots:
                if i.collides_with(x):
                    log_event("asteroid_shot")
                    x.kill()
                    i.split()
        for i in drawable:
            i.draw(screen)
        pygame.display.flip()
        x = clock.tick(60)
        dt = x/1000


if __name__ == "__main__":
    main()
