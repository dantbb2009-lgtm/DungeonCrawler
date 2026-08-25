import pygame
import pytmx
import csv
import os
import sys
import random

#initialize pygame
pygame.init()
#setup screen configuraiton
windowSize = pygame.FULLSCREEN
WIN = pygame.display.set_mode((0, 0), windowSize)
pygame.display.set_caption("Dungeon Game Demo")



tile_map = pytmx.load_pygame("map/First Floor.tmx", pixelalpha = True)

scale = 2
tile_size = tile_map.tilewidth * scale

screen_width, screen_height = WIN.get_size()

map_width = tile_map.width * tile_size
map_height = tile_map.height * tile_size

offset_x = (screen_width - map_width) // 2
offset_y = (screen_height - map_height) // 2


def draw_map(tile_map, surface, offset_x, offset_y):
    for layer in tile_map.visible_layers:                   #tile_map.visible_layers gives you the layers that are currently visible and the for loop goes through a layer at atime
        if not isinstance(layer, pytmx.TiledTileLayer):     #checks if the layer is a tiled tile layer, if it isnt, then not is instance is true, so it continues to the next layer
            continue
        for x, y, gid in layer:                             #loops through each tile in a layer   #gid is Global Tile ID so if x=4 and y=10 and gid=14, tile 14 is put at position (4, 10)
            tile = tile_map.get_tile_image_by_gid(gid)      #takes the gid and finds the image associated with it in the tileset
            if tile is not None:                            #checks if a tile is found, if it isn't then it doesnt attempt to draw it, if it did, the if statement runs
                tile = pygame.transform.scale(
                    tile,                                   #scales the tile
                    (tile_size, tile_size)
                )
                surface.blit(tile, (offset_x + x * tile_size, offset_y + y * tile_size)       #blit draws the tile at this position

                             )

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    WIN.fill((0, 0, 0))
    draw_map(tile_map, WIN, offset_x, offset_y)
    pygame.display.flip()
    clock.tick(60) 

pygame.quit()














