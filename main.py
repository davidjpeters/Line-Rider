import pygame, os
from pytmx.util_pygame import load_pygame

from player import Player
from brush import Brush
pygame.init()

displayInfo = pygame.display.Info()
screen = pygame.display.set_mode((displayInfo.current_w*0.95, displayInfo.current_h*0.95))
display = pygame.Surface((displayInfo.current_w, displayInfo.current_h))
canvas = pygame.Surface((displayInfo.current_w, displayInfo.current_h), pygame.SRCALPHA)
clock = pygame.time.Clock()

running = True
dt = 0

player = Player(displayInfo.current_w//2, displayInfo.current_h//2)
brush = Brush()
pygame.draw.line(canvas, "black", (player.front.pos.x + 10, player.front.pos.y + 10), (player.back.pos.x - 10, player.back.pos.y + 10), 3)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()

    #pygame.draw.rect(display, (251, 252, 237), (0, 0, displayInfo.current_w, displayInfo.current_h))
    display.fill((251, 252, 237))

    brush.draw(canvas)

    player.control(keys, dt)
    player.update(keys, dt, canvas)
    player.solve_stick()
    player.resolve_collisions(canvas)
    player.draw(display)

    screen.blit(display, (0, 0))
    screen.blit(canvas, (0, 0))
    pygame.display.flip()

    dt = clock.tick(60) / 1000

pygame.quit()

