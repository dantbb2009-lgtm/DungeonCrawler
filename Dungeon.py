import pygame
import sys
import random
import Floors

#initialize pygame
pygame.init()

cfloor = Floors.floor1.tiles
print(cfloor)
#setup screen configuraiton
windowSize = pygame.FULLSCREEN
WIN = pygame.display.set_mode((0, 0), windowSize)
pygame.display.set_caption("Dungeon Game Demo")

def update_map(cfloor, tile_size, mapping):
    print(len(cfloor))
    print(len(cfloor[0]))
    for x in range(len(cfloor[0])):
        for y in range(len(cfloor)):
            WIN.blit(mapping[cfloor[y][x]], (x*tile_size, y*tile_size))



#store screen dimensions
WINSize = (WIN.get_size())
tile_size = int(WINSize[1]) // len(cfloor) /2


#set colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
WALL_COLOUR = (100, 100, 100)
FLOOR_COLOUR = (50, 50, 50)

#This function copies the tile image from the png file at the coordinates that you input
def get_tile(atlas, column, row):
    tile = atlas.subsurface(
        (column * 16, row * 16, 16, 16)
    ).copy()
    return pygame.transform.scale(tile, (tile_size, tile_size))



#Load atlases to get tiles from
wall_atlas = pygame.image.load(
    "atlas_walls_low-16x16.png"
).convert_alpha()                   #convert_alpha() converts the image to a format that Pygame can use while preserving any transparent parts of the image

floor_atlas = pygame.image.load(
    "atlas_floor-16x16.png"
).convert_alpha()

#map colours to tile numbers
mapping = {"0": get_tile(floor_atlas, 0, 0),
           "1": get_tile(wall_atlas, 0, 0),
           "2": get_tile(wall_atlas, 0, 3),
           "3": get_tile(wall_atlas, 1, 0),
           "4": get_tile(wall_atlas, 0, 2)
        }

for key in mapping:
    mapping[key] = pygame.transform.scale(mapping[key], (tile_size, tile_size))

changes = True

done = False
while not done:
    if changes:
        update_map(cfloor, tile_size, mapping)
        changes = False

    pygame.display.flip()

#main game loop
#clock = pygame.time.Clock()
#running = True
#while running:
#    clock.tick(60)

#    for event in pygame.event.get():
#        if event.type == pygame.QUIT:
#            running = False
        


