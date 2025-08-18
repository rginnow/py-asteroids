import pygame
from constants import *
from player import Player

def main():
    pygame.init()

    # initial setup
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # build objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Quitting Astroids!")
                return

        # update player data
        player.update(dt)

        # paint the screen
        screen.fill("black")

        # draw the player on the screen
        player.draw(screen)

        # the last action loop
        pygame.display.flip()

        # limit framerate at 60fps
        dt = clock.tick(60) / 1000


# don't modify below here
if __name__ == "__main__":
    main()
