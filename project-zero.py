import pygame, worldData, keybind
from sys import exit
pygame.init()

currentRoom = worldData.generateDungeon()
worldData.generateExits() #yeahh i gave up

FPS = 60
fpsClock = pygame.time.Clock()
sizes = pygame.display.get_desktop_sizes()
scaled_sizes = [(int(w * 3 / 4), int(h * 3 / 4)) for w, h in sizes]
WINDOW_WIDTH, WINDOW_HEIGHT = scaled_sizes[0]

def main () :
  running = True
  while running :
    for event in pygame.event.get() :
      if event.type == pygame.QUIT :
         running = False
      if event.type == pygame.KEYDOWN:
         key = event.key
         checkKey(key)
         moveRooms()

    pygame.display.update() # Render elements of the game
    fpsClock.tick(FPS)

# MIGHT PUT THIS IN A SEPARATE SCRIPT IN FUTURE
def checkKey(key): #i gave up bro
    global currentRoom
    if key in keybind.keybinds["north"]:
        direction = "north"
    elif key in keybind.keybinds["south"]:
        direction = "south"
    elif key in keybind.keybinds["west"]:
        direction = "west"
    elif key in keybind.keybinds["east"]:
        direction = "east"
    else:
        return
    currentRoom = worldData.moveRooms(currentRoom, direction)
    print("Current room:", currentRoom)
   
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

class Room: #???
   def __init__(self, name, objects=None, exits=None):
      self.name = name
      self.objects = objects or {}
      self.exits = exits or {}

def moveRooms():
   pass

gameSetup()

if __name__ == "__main__":
    main()