import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import *
from shot import Shot


def main():
    pygame.init()
    # print("Starting Asteroids!")
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    start_x = SCREEN_WIDTH / 2
    start_y = SCREEN_HEIGHT / 2 

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(start_x, start_y)

    asteroidfield = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))

        # player.update(dt)
        # player.draw(screen)

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collision_detection(shot):
                    asteroid.split()
                    shot.kill()
                    break
            if asteroid.collision_detection(player):
                print("Game over!")
                pygame.quit()
                return


        for sprite in updatable:
            sprite.update(dt)

        for sprite in drawable:
            sprite.draw(screen)


        pygame.display.flip()
        clock.tick(60)
        dt = clock.get_time() / 1000  # Convert milliseconds to seconds



if __name__ == "__main__":
    main()
