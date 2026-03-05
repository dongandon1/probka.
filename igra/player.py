import pygame

pygame.init()

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 50
        self.image = pygame.transform.scale(pygame.image.load("Image20250612170547.png"), (self.width, self.height))
        self.hitbox = pygame.Rect(x, y, self.width, self.height)
        self.speed = 5
        self.desh_speed = 30
        self.jump_power = 5
        self.standing = False
        self.vspeed =1

    def move_left(self):
        if self.x >= 0:
            self.x -= self.speed

    def move_riet(self):
        if self.x <= 1000 - self.height:
            self.x += self.speed

    def desh_left(self):
        if self.x >= 0:
            self.x -= self.desh_speed

    def desh_riet(self):
        if self.x <= 1000 - self.height:
            self.x += self.desh_speed

    def update_hitbox(self):
        self.hitbox.x = self.x
        self.hitbox.y = self.y

    def gravite(self):
        if not self.standing:
            self.y += self.vspeed
            self.vspeed += 0.1

    def ckeck_standing(self, platform):
        if platform.hitbox.colliderect(self.hitbox):
            if self.hitbox.bottom <= platform.hitbox.top + 10 and self.vspeed >= 0:
                self.y = platform.hitbox.top - self.height
                self.vspeed = 0
                self.standing = True
                return True
        else:
            self.standing = False
            return False

    def jump(self):
        if self.standing:
            self.vspeed = -self.jump_power