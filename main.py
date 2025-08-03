import pygame
from constants import *
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    #Groups
    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    #Player
    Player.containers = (updateable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    while True:
        #Pool events (key presses, and more?)
        for event in pygame.event.get():
            #Make the window 'close' button work
            if event.type == pygame.QUIT:
                return
        
        #Update
        updateable.update(dt)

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
