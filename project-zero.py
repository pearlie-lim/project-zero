import pygame
from sys import exit
pygame.init()

FPS = 60
fpsClock = pygame.time.Clock()
sizes = pygame.display.get_desktop_sizes()
scaled_sizes = [(int(w * 3 / 4), int(h * 3 / 4)) for w, h in sizes]
WINDOW_WIDTH, WINDOW_HEIGHT = scaled_sizes[0]

# Game loop
def main () :
  running = True

  while running :
    for event in pygame.event.get() :
      if event.type == pygame.QUIT :
         running = False
      
    # Render elements of the game
    pygame.display.update()
    fpsClock.tick(FPS)

def gameSetup ():
  WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
  pygame.display.set_caption('Project Zero')           # Edit game title here
  icon = pygame.image.load("icon.png")
  pygame.display.set_icon(icon)

  player = Character("playerKnife")

  WINDOW.fill("white")
  WINDOW.blit(player.img, player.imgLocation)

class Character:
    def __init__(self, charType):
        self.imgPath="graphics\\" + charType + ".png"
        self.location = WINDOW_WIDTH*1/2, WINDOW_HEIGHT*1/2
        self.draw()
    
    def draw(self):
       self.img = pygame.image.load(self.imgPath)
       self.imgLocation = self.img.get_rect()
       self.imgLocation.center = self.location

class gameState:
   #if game over
   #if quit
   #if key pressed
   pass

gameSetup()

if __name__ == "__main__":
    main()