# Simple RPG dungeon crawler in python
# By @Pearlie-Lim
# Credits to Ryans Tutorials for the pygame template 

import pygame, sys, random
from pygame.locals import *
pygame.init()

# Characters
class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

# Load icon image
new_icon = pygame.image.load("icon.png")
pygame.display.set_icon(new_icon)

# Colours
BACKGROUND = (255, 255, 255)
 
# Setup Game & Screen
FPS = 60
fpsClock = pygame.time.Clock()
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 800
 
WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Project Zero')                        # Edit game title here

# The main function that controls the game
def main () :
  player = Character("Player", 100)     # See Gamedev Log 1
  looping = True
  
  # The main game loop
  while looping :
    # Get inputs
    for event in pygame.event.get() :
      if event.type == QUIT :
        pygame.quit()
        sys.exit()
    
    # Processing
    # This section will be built out later
 
    # Render elements of the game
    WINDOW.fill(BACKGROUND)
    pygame.display.update()
    fpsClock.tick(FPS)
   
main()