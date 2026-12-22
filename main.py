import pygame

from asteroidfield import *
from constants import *
from logger import log_state
from player import Player


def main():
    # pygame init and display init
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # frame timing variables
    clock = pygame.time.Clock()
    dt = 0.0

    # group init
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    # player init
    Player.containers = (updatable, drawable)
    player_sprite = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # asteroid init
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # make background black
        screen.fill("black")

        # update updatable container
        updatable.update(dt)

        # draw all sprites
        for sprite in drawable:
            sprite.draw(screen)

        # display buffer to screen
        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
