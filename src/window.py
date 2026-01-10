import pygame
from PIL import Image
import button, assets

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

# Load assets
play0_img, play1_img, options0_img, options1_img, exit0_img, exit1_img = assets.main_menu()

def get_image_size():
    img = Image.open("assets/buttons/play0.png")
    w, h = img.size
    return w, h

img_width, _ = get_image_size() # Ignore returned hight

# Position buttons on screen
play_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 200, play0_img, play1_img, 0.5)
options_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 400, options0_img, options1_img, 0.5)
exit_btn = button.Button((WINDOW_WIDTH/2 - img_width/4), 600, exit0_img, exit1_img, 0.5)

# Main game loop - updates 60 times per second (60fps)
game_running = True
print("Debug: Game running...")
while game_running:

    # Clears the screen every frame, must be called before drawing assets
    window.fill(background_colour)

    if play_btn.update():
        print("Play game selected")

    if options_btn.update():
        print("Options selected")

    if exit_btn.update():
        print("Exit selected")
        game_running = False

    # Draw menu buttons
    play_btn.draw(window)
    options_btn.draw(window)
    exit_btn.draw(window)

    # Closes game window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_running = False

    pygame.display.update()

pygame.quit()
print("Debug: Game finished.")