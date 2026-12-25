import pygame
from sys import exit

pygame.init()
FPS = 60
key=""
fpsClock = pygame.time.Clock()
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 800

def main () :
  player = Character("Player", 100)
  running = True

  # The main game loop
  while running :
    for event in pygame.event.get() :
      if event.type == pygame.QUIT :
         running = False
      elif event.type == pygame.KEYDOWN:
         match event.key:
            case pygame.K_w:
               key="w"
            case pygame.K_a:
               key="a"
            case pygame.K_s:
               key="s"
            case pygame.K_d:
               key="d"

    # Processing
    # This section will be built out later
 
    # Render elements of the game
    pygame.display.update()
    fpsClock.tick(FPS)

class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

def importGraphics():
   pass

def gameSetup ():
  WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
  pygame.display.set_caption('Project Zero')           # Edit game title here

  icon = pygame.image.load("icon.png")
  pygame.display.set_icon(icon)

gameSetup()

if __name__ == "__main__":
    main()