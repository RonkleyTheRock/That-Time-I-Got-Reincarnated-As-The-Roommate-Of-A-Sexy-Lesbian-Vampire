import pygame
import settings
import Character
#initialising pygame
pygame.init()


#making da screen
screen = pygame.display.set_mode((settings.ScreenWidth, settings.ScreenHeight))
pygame.display.set_caption("Demo")

player=Character.Angel(200, 200,0.5,5)

clock=pygame.time.Clock()


#def player actions variable
moving_left=False
moving_right=False

#background
def draw_bg():
    screen.fill(settings.BgColor)
    pygame.draw.line(screen, settings.BgColor, (0, 500), (settings.ScreenWidth, 500))

run=True
while run:
    #anti sandevistan procedure
    draw_bg()
    player.update_animation()
    #like a minecraft tickrate
    clock.tick(settings.FPS)
    #renders the player
    player.draw()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                moving_left = True
                player.handle_keydown(event.key)
            elif event.key == pygame.K_d:
                moving_right = True
                player.handle_keydown(event.key)
            elif event.key == pygame.K_SPACE and player.alive:
                player.jump = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                moving_left = False
            elif event.key == pygame.K_d:
                moving_right = False

    #update player actions
    if player.alive:
        if player.in_air:
            player.update_action(2) #2: jump
        elif moving_left or moving_right:
            player.update_action(1) #1: run
        else:
            player.update_action(0) #0: idle
        player.move(moving_left, moving_right)

    pygame.display.update()
pygame.quit()
