import pygame
from constants import *

def main():
    pygame.init()

    #print("Starting Asteroids!")
    
    clock = pygame.time.Clock()
    dt = 0

    screen = pygame.display.set_mode(size=(SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # main game loop
    while True:
        #kill the app if the window is closed
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        #draw a rectangle and fill with black for the game screen
        screen.fill((0,0,0))

        #refresh the screen
        pygame.display.flip()

        #framerate limit to 60 fps
        dt = clock.tick(60) / 1000
        

if __name__ == "__main__":
    main()
