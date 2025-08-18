# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *

def main():
    pygame.init()

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # initalize the game screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # build the timer/clock
    clock = pygame.time.Clock()
    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Quitting Astroids!")
                return

        screen.fill((0,0,0))

        # second to last, hold us at 60fps
        dt = (clock.tick(60) / 1000)

        # always call this last in the loop
        pygame.display.flip()


# don't modify below here
if __name__ == "__main__":
    main()
