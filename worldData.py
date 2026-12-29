# contains data on the map layout and exits
import random

roomPositions = {} #room id and coor
dungeon = {} #room id and object

def generateDungeon():
    roomPositions.clear()
    dungeon.clear()

    rooms = ["A", "B", "C", "D", "E"]
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

    random.shuffle(rooms)
    startRoom = rooms[0]
    roomPositions[startRoom] = (0, 0)

    for room in rooms[1:]:
        while True:
            parent = random.choice(list(roomPositions.keys()))
            dx, dy = random.choice(directions)

            x = roomPositions[parent][0] + dx
            y = roomPositions[parent][1] + dy

            if (x, y) not in roomPositions.values():
                roomPositions[room] = (x, y)
                break

    for room, coordinate in roomPositions.items():
        print(room, coordinate)

    return startRoom
        
def generateExits():
    directions = {
        (0, -1): "north",
        (0, 1): "south",
        (-1, 0): "west",
        (1, 0): "east"
    }

    for room, (x, y) in roomPositions.items():
        dungeon[room] = {}

        for other, (ox, oy) in roomPositions.items():
            dx = ox - x
            dy = oy - y

            if (dx, dy) in directions:
                dungeon[room][directions[(dx, dy)]] = other

def moveRooms(currentRoom, direction):
    if direction in dungeon[currentRoom]:
        return dungeon[currentRoom][direction]

    return currentRoom

startRoom = generateDungeon()
generateExits()

for room, exits in dungeon.items():
    print(room, exits)

currentRoom = startRoom