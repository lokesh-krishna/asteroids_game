import pygame
import constants
import player
import asteroid
import asteroidfield
import shot
import sys


def main():
    pygame.init()

    print("Starting Asteroids!")

    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # create groups
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots_fired = pygame.sprite.Group()

    # asteroids
    asteroid.Asteroid.containers = (asteroids, updatables, drawables)
    asteroidfield.AsteroidField.containers = updatables
    asteroid_field = asteroidfield.AsteroidField()

    # create player
    player.Player.containers = (updatables, drawables)
    my_player = player.Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)

    # shots
    shot.Shot.containers = (updatables, drawables, shots_fired)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        # limit framerate to 60 fps
        dt = clock.tick(60) / 1000

        # refresh
        for drawable in drawables:
            drawable.draw(screen)
        updatables.update(dt)
        for item in asteroids:
            if item.collision_detection(my_player):
                print("Game over!")
                sys.exit()
            for fired_shot in shots_fired:
                if item.collision_detection(fired_shot):
                    fired_shot.kill()
                    item.split()
        pygame.display.flip()


if __name__ == "__main__":
    main()
