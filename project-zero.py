import pygame
from sys import exit
import worldData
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
      if event.type == pygame.KEYDOWN:
         key = event.key
         checkKeypress(key)

    # Render elements of the game
    pygame.display.update()
    fpsClock.tick(FPS)

# MIGHT PUT THIS IN A SEPARATE SCRIPT IN FUTURE
def checkKeypress(key):
   if key == pygame.K_UP or pygame.K_w : # do this in keybind.py
      print("its upping time")
   if key == pygame.K_DOWN:
      pass
   if key == pygame.K_LEFT:
      pass
   if key == pygame.K_RIGHT:
      pass
   
def gameSetup ():
  WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
  pygame.display.set_caption('Project Zero')           # Edit game title here
  icon = pygame.image.load("icon.png")
  pygame.display.set_icon(icon)

  player = Character("playerKnife")

  WINDOW.fill("white")
  WINDOW.blit(player.img, player.imgPosition)

class Character:
    def __init__(self, charType):
        self.imgPath="graphics\\" + charType + ".png"
        self.position = WINDOW_WIDTH/2, WINDOW_HEIGHT/2
        self.draw()
    
    def draw(self):
       self.img = pygame.image.load(self.imgPath)
       self.imgPosition = self.img.get_rect()
       self.imgPosition.center = self.position

gameSetup()

if __name__ == "__main__":
    main()