import pygame
import sys
from player import Player
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event

def main():
    # Initialize pygame
    pygame.init()
    print("Starting Asteroids with pgame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    #Get new instance of pygame GUI screen 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

    # Configure FPS 
    clock = pygame.time.Clock() 
    dt = 0 # delta time 

    # Grouping sprite objects 
    updatable = pygame.sprite.Group() # hold objects that can be updated
    drawable = pygame.sprite.Group() # holds objects that can be drawn
    asteroids = pygame.sprite.Group() 
    shots = pygame.sprite.Group() 

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, drawable, updatable)

    # Create player instance 
    player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2) 

    # create asteroid field 
    asteroid_field_ = AsteroidField()

    # game loop 
    while True: 
        log_state()

        # Loop for getting all events inside game window
        for event in pygame.event.get():
            # Close game window if 'x' is pressed 
            if event.type == pygame.QUIT: 
                return 
            
        screen.fill((0, 0, 0)) # Fill screen with black
        updatable.update(dt)

        # Check for collisions between asteroids and shots
        for asteroid in asteroids: 
            for shot in shots: 
                if shot.collides_with(asteroid): # If shot hits asteroid
                    log_event("asteroid_shot") 
                    # asteroid.kill()
                    asteroid.split()
                    shot.kill()
            if player.collides_with(asteroid): # If player collides with asteroid
                log_event("player_hit") 
                print("Game over!")
                sys.exit()
        
        for sprite in drawable: 
            sprite.draw(screen)
        pygame.display.flip() #Refresh screen at end of each iteration 
        elapsed = clock.tick(60) # returns time elapsed since last time called
        dt = elapsed/1000 #convert to seconds and save in delta 
        

if __name__ == "__main__":
    main()
