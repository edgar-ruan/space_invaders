import pygame
import sys
from GameClass import Game

# --- Inicialización ---
pygame.init()
pygame.font.init()

# --- Ventana ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invaders")

# --- Instancia del juego ---
font = pygame.font.SysFont('comicsans', 30)
game = Game(font, FPS=60, lives=3, window=window,
            screen_width=SCREEN_WIDTH, screen_height=SCREEN_HEIGHT, bullets=5)


def update_HUD():
    window.fill((0, 0, 0))
    game.draw_HUD()
    pygame.display.update()


# --- Bucle principal ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        if game.bullets > 0:
            game.bullets -= 1
            print("¡Pum! Quedan {} balas.".format(game.bullets))
        else:
            print("¡No quedan balas!")

    update_HUD()

    if game.over():
        running = False

    if game.escape():
        running = False

pygame.quit()
sys.exit()