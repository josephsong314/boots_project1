import pygame
import sys
from logger import log_state, log_event
from constants import*
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():

    # Step 1: Initialize pygame
    pygame.init()

    

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    #create the groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # set both groups as containers for player
    Player.containers = (updatable, drawable, shots)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)

    # create the player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    clock = pygame.time.Clock()
    dt = 0 

    #Infinite loop
    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # Step 5: Tick the clock (limit to 60 FPS)
        dt = clock.tick(60) / 1000  # convert from ms to seconds

        #Update using the group instead of the player directly
        updatable.update(dt)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.shoot()

        # ehck collisions after updates
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        # log game state
        log_state()

        #draws using the drawable group
        screen.fill((0, 0, 0))
        for obj in drawable:
            obj.draw(screen)
    
        pygame.display.flip()

    


if __name__ == "__main__":
    main()
