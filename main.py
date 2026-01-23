import pygame
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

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

    Player.containers = (updatable, drawable)

    # Create player instance 
    player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2) 


    # game loop 
    while True: 
        log_state()

        # Loop for getting all events inside game window
        for event in pygame.event.get():
            screen.fill((0, 0, 0)) # Fill screen with black
            # player.draw(screen) 
            # player.update(dt)

            updatable.update(dt)
            
            for sprite in drawable: 
                sprite.draw(screen)
            pygame.display.flip() #Refresh screen at end of each iteration 

            # Close game window if 'x' is pressed 
            if event.type == pygame.QUIT: 
                return 

        elapsed = clock.tick(60) # returns time elapsed since last time called
        dt = elapsed/1000 #convert to seconds and save in delta 
        

if __name__ == "__main__":
    main()
