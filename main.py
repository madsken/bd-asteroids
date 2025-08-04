import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    #Groups
    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #Asteroids
    Asteroid.containers = (asteroids, updateable, drawable)

    #Asteroid field
    AsteroidField.containers = updateable
    asteroid_field = AsteroidField()

    #Shot
    Shot.containers = (shots, updateable, drawable)

    #Player
    Player.containers = (updateable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0

    while True:
        #Pool events (key presses, and more?)
        for event in pygame.event.get():
            #Make the window 'close' button work
            if event.type == pygame.QUIT:
                return
        
        #Update
        updateable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                print("Game over!")
                sys.exit()
            
            for shot in shots:
                if asteroid.collides_with(shot):
                    asteroid.split()
                    shot.kill()


        #Draw screen
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)


        #Update display
        pygame.display.flip()

        #lock framerate to 60
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
