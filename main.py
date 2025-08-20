import pygame
from constants import *
from player import Player

def main():
    pygame.init()

    # initial setup
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # create containers/groups
    drawable = pygame.sprite.Group()
    updatable = pygame.sprite.Group()

    # build objects
    Player.containers = (drawable, updatable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        screen.fill("black")

        for obj in drawable:
            obj.draw(screen)

        # the last action loop
        pygame.display.flip()

        # limit framerate at 60fps
        dt = clock.tick(60) / 1000


# don't modify below here
if __name__ == "__main__":
    main()
