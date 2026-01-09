#!/usr/bin/env python

import pygame

# Init game window
width, heigh = 1200, 800
window = pygame.display.set_mode((width, heigh))
# window = pygame.display.set_mode(flags=pygame.FULLSCREEN)
pygame.display.set_caption("Go Fish!")
background_colour = (34, 139, 34)
window.fill(background_colour)

pygame.display.flip()

# Close game window
game_running = True
while game_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_running = False