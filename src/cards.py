#!/usr/bin/python

SUIT = ["hearts", "diamonds", "clubs", "spades"]
RANK = ["a", "2", "3", "4", "5", "6", "7", "8", "9", "10", "j", "q", "k"]

class Cards(pygame.sprite.Sprite):

    def __init__(self, suit, rank):
        self.suit = suit,
        self.rank = rank


    # https://www.pygame.org/docs/tut/tom_games4.html