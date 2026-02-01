#to use pygame library
import pygame
import sys
#Modules
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import  Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    #set screen size
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    #Create Sprite Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    #Add classes to sprite groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)


    #Create objects
    #Create player with original position (x, y) in center of screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    #Create Asteroid fild
    asteroid_field = AsteroidField()

    #Game loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        #update objets in updatable group (position and status)
        updatable.update(dt)
        #check for asteroid colision with player
        for asteroid in asteroids:
            if (asteroid.collides_with(player)):
                    log_event("player_hit")
                    print("Game Over!")
                    sys.exit()
        #check for shot colision with asteroid
        for asteroid in asteroids:
             for shot in shots:
                  if (asteroid.collides_with(shot)):
                       log_event("asteroid_shot")
                       asteroid.split()
                       shot.kill()
        #clear screen
        screen.fill("black")
        #draw objects in drawable group
        for sprite in drawable:
            sprite.draw(screen)
        #show updated screen    
        pygame.display.flip()

        #limit framerate to 60 FPS
        dt = clock.tick(60) / 1000

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
