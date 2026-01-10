import pygame

class Button():
    def __init__(self, x, y, image, scale):
        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(image, (int(width*scale), int(height*scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    def draw(self, window):
        action = False
        mouse_pos = pygame.mouse.get_pos()

        # If mouse is over button
        if self.rect.collidepoint(mouse_pos):

            # If button is clicked
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                print("Clicked!")
                action = True
            
        # If button is not clicked
        if pygame.mouse.get_pressed()[0] == 0 and self.clicked == True:
            self.clicked = False
            action = False

        window.blit(self.image, (self.rect.x, self.rect.y))

        return action