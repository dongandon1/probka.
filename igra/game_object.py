import pygame
import random

class Platform:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(pygame.image.load("Image20250619172821.png"), (width, height))
        self.hitbox =pygame.Rect(x, y, width, height)

class Trap:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(pygame.image.load("Image20250612170318.png"), (width, height))
        self.hitbox = pygame.Rect(x, y, width-10, height-10)

class Portal:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(pygame.image.load("Image20250612170324.png"), (width, height))
        self.hitbox = pygame.Rect(x, y, width, height)

class Coine:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 50
        self.image = pygame.transform.scale(pygame.image.load("Image20250612170331.png"), (self.width, self.height))
        self.hitbox = pygame.Rect(x, y, self.width, self.height)
