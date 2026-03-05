import pygame
import random
from lvl_1 import level_1
from lvl2 import level_2
from level_3 import level_3
from level_4 import level_4
from lvl_5 import level_5

WIDTH, HEIGHT = 800, 800

light_imege = pygame.transform.scale(pygame.image.load("img_3.png"), (100, 100))
dark_imege = pygame.transform.scale(pygame.image.load("img_5.png"), (100, 100))

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
font = pygame.font.Font(None, 30)
class Button:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 100
        self.hitbox = pygame.Rect(x, y, self.size, self.size)
buttons = []
for i in range(9):
    x = i%3*130 + 50
    y = i//3*130 +50
    buttons.append(Button(x, y))
file = open("save.txt", "r")
last_leval = int(file.read())
file.close()
exit_button = Button(700, 700)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if exit_button.hitbox.collidepoint((pygame.mouse.get_pos())):
                pygame.quit()
                exit()
            for i, button in enumerate(buttons):
                if button.hitbox.collidepoint((pygame.mouse.get_pos())):
                    exec(f"level_{i+1}()")

    screen.fill((0, 250, 1))
    for i, button in enumerate(buttons):
        if i+1 <= last_leval:
            screen.blit(light_imege, button.hitbox)
            screen.blit(font.render(f"LeveL {i + 1}", True, (250, 250, 250)), (button.x + 15, button.y + 35))
        else:
            screen.blit(dark_imege, button.hitbox)
            screen.blit(font.render(f"LeveL {i+1}", True, (250, 25, 25)),(button.x + 15, button.y + 35))
    screen.blit(light_imege, exit_button.hitbox)
    screen.blit(font.render(f"exit", True, (255, 25, 25)), (exit_button.x + 25, exit_button.y + 45))
    screen.blit(font.render(f"POWER RUN ", True, (255, 250, 250)), (250, 20))
    pygame.display.flip()
    pygame.time.Clock().tick(60)