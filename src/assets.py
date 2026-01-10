import pygame

def main_menu():
    play0_img = pygame.image.load('assets/buttons/play0.png').convert_alpha()
    play1_img = pygame.image.load('assets/buttons/play1.png').convert_alpha()
    options0_img = pygame.image.load('assets/buttons/options0.png').convert_alpha()
    options1_img = pygame.image.load('assets/buttons/options1.png').convert_alpha()
    exit0_img = pygame.image.load('assets/buttons/exit0.png').convert_alpha()
    exit1_img = pygame.image.load('assets/buttons/exit1.png').convert_alpha()
    return play0_img, play1_img, options0_img, options1_img, exit0_img, exit1_img