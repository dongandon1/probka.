def level_5():
    import pygame
    from game_object import Portal, Trap, Coine, Platform
    from player import Player

    score = 0
    pygame.init()
    screen = pygame.display.set_mode((1000, 600))
    font = pygame.font.Font(None, 30)
    big_font = pygame.font.Font(None, 46)
    bg_imege = pygame.transform.scale(pygame.image.load("img_8.png"), (1000, 600))

    platforms = []
    traps = []
    coines = []

    platforms.append(Platform(0, 200, 200, 50))
    platforms.append(Platform(0, 500, 200, 50))

    traps.append(Trap(400, 400, 50, 50))
    traps.append(Trap(450, 400, 50, 50))
    traps.append(Trap(350, 400, 50, 50))
    traps.append(Trap(500, 400, 50, 50))
    traps.append(Trap(300, 400, 50, 50))
    traps.append(Trap(250, 400, 50, 50))
    traps.append(Trap(200, 250, 50, 50))
    coines.append(Coine(5, 600))

    portal = Portal(0, 400, 50, 50)

    player = Player(0, 50)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        for trap in traps:
            if trap.hitbox.colliderect(player.hitbox):
                while True:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            exit()
                    screen.blit(font.render("GAME OVER", True, (255, 0, 0)), (300, 300))
                    screen.blit(font.render("PRES R TO RESTART", True, (255, 0, 0)), (300, 400))
                    pygame.display.flip()
                    if pygame.key.get_pressed()[pygame.K_r]:
                        return

        if player.hitbox.y >= 600:
                while True:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            exit()
                    screen.blit(font.render("GAME OVER", True, (255, 0, 0)), (300, 300))
                    screen.blit(font.render("PRES R TO RESTART", True, (255, 0, 0)), (300, 400))
                    pygame.display.flip()
                    if pygame.key.get_pressed()[pygame.K_r]:
                        return
        for coine in coines:
            if coine.hitbox.colliderect(player.hitbox):
                score += 1
        if portal.hitbox.colliderect(player.hitbox):
            file = open("save.txt", "r")
            record = int(file.read())
            file.close()
            if record <4:
                file = open("save.txt", "w")
                file.write("6")
                file.close()
            level_5()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            player.move_left()
        elif keys[pygame.K_d]:
            player.move_riet()
        elif keys[pygame.K_SPACE]:
            player.jump()
        elif keys[pygame.K_q]:
            player.desh_left()
        elif keys[pygame.K_e]:
            player.desh_riet()

        player.gravite()
        player.update_hitbox()

        screen.blit(bg_imege, (0, 0))
        screen.blit(player.image, player.hitbox)

        for platform in platforms:
            screen.blit(platform.image, platform.hitbox)
            pygame.draw.rect(screen, (0, 255, 0), platform.hitbox, 2)
        for platform in platforms:
            if player.ckeck_standing(platform):
                break
        for coine in coines:
            screen.blit(coine.image, coine.hitbox)
        for trap in traps:
            screen.blit(trap.image, trap.hitbox)

        screen.blit(portal.image, portal.hitbox)
        pygame.draw.rect(screen, (255, 0, 0), player.hitbox, 2)

        score_text = font.render(f"{score}", True, (255, 255, 255))
        screen.blit(score_text, (220, 10))
        pygame.display.flip()
        pygame.time.Clock().tick(60)