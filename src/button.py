import pygame

class Button():
    def __init__(self, x, y, image1, image2, scale):
        width = image1.get_width()
        height = image1.get_height()
        self.image1 = pygame.transform.scale(image1, (int(width*scale), int(height*scale)))
        self.image2 = pygame.transform.scale(image2, (int(width*scale), int(height*scale)))
        self.image = self.image1
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    # Returns true if clicked, false if not
    def update(self):
        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()[0]
        action = False

        # Change sprites from not-pressed state to pressed state as long as LMB is pressed on button
        if self.rect.collidepoint(mouse_pos):
            if mouse_pressed == 1:
                self.image = self.image2

                if not self.clicked:
                    self.clicked = True
                    action = True
            else:
                self.image = self.image1
                self.clicked = False
        else:
            self.image = self.image1
            self.clicked = False

        return action
    
    def draw(self, surface):
        surface.blit(self.image, self.rect)
