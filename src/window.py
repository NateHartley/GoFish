#!/usr/bin/env python

import pygame
from PIL import Image
import button

# Init game window
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Go Fish!")
background_colour = (34, 139, 34)
window.fill(background_colour)
pygame.display.flip()

# Set game to 60fps
clock = pygame.time.Clock()
clock.tick(60)

# Load menu assets
play0_img = pygame.image.load('assets/buttons/play0.png').convert_alpha()
play1_img = pygame.image.load('assets/buttons/play1.png').convert_alpha()
options0_img = pygame.image.load('assets/buttons/options0.png').convert_alpha()
options1_img = pygame.image.load('assets/buttons/options1.png').convert_alpha()
exit0_img = pygame.image.load('assets/buttons/exit0.png').convert_alpha()
exit1_img = pygame.image.load('assets/buttons/exit1.png').convert_alpha()

def get_image_size():
    img = Image.open("assets/buttons/play0.png")
    w, h = img.size
    return w, h

img_width, _ = get_image_size() # Ignore returned hight

# Position buttons on screen
play0_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 200, play0_img, 0.5)
play1_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 200, play1_img, 0.5)
option0_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 400, options0_img, 0.5)
option1_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 400, options1_img, 0.5)
exit0_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 600, exit0_img, 0.5)
exit1_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 600, exit1_img, 0.5)

# Main game loop - updates 60 times per second (60fps)
game_running = True
print("Debug: Game running...")
while game_running:

    # Clears the screen every frame, must be called before drawing assets
    window.fill(background_colour)

    if pygame.mouse.get_pressed()[0] == 0:
        play_clicked = False
        option_clicked = False
        exit_clicked = False

    # If 'Play' button is clicked
    # Only updates for one frame every second
    if play0_btn.draw(window):
        play_clicked = True
        print("Play game selected")

    # Displays 'Play' button in pressed state as long as LMB is held down
    if play_clicked and pygame.mouse.get_pressed()[0] == 1:
        play1_btn.draw(window)
        
    if option0_btn.draw(window):
        option_clicked = True
        print("Options selected")

    if option_clicked and pygame.mouse.get_pressed()[0] == 1:
        option1_btn.draw(window)
        
    if exit0_btn.draw(window):
        exit_clicked = True
        print("Exit selected")
        game_running = False

    if exit_clicked and pygame.mouse.get_pressed()[0] == 1:
        exit1_btn.draw(window)

    # Closes game window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_running = False

    pygame.display.update()

pygame.quit()
print("Debug: Game finished.")