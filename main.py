import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    # Initialize pygame
    pygame.init()
    print("Starting Asteroids with pgame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    #Get new instance of pygame GUI screen 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

    # game loop 
    while True: 
        log_state()

        # Loop for getting all events inside game window
        for event in pygame.event.get():
            screen.fill((0, 0, 0)) # Fill screen with black 
            pygame.display.flip() #Refresh screen at end of each iteration 

            # Close game window if 'x' is pressed 
            if event.type == pygame.QUIT: 
                return 


if __name__ == "__main__":
    main()
