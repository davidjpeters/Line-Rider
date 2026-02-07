import pygame, os

class Brush:
    def __init__(self):
        self.last_pos = None
        self.color = (0, 0, 0)
        self.size = 4

    def draw(self, surface):
        if pygame.mouse.get_pressed()[0]:  # left click
            pos = pygame.mouse.get_pos()

            if self.last_pos:
                pygame.draw.line(surface, self.color, self.last_pos, pos, self.size)

            self.last_pos = pos
        else:
            self.last_pos = None
