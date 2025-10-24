import pygame

class Drawable:
    def __init__(self, x, y, width, height):
        self.x, self.y = x, y
        self.width, self.height = width, height

        self.surface = pygame.Surface((self.width, self.height), flags=pygame.SRCALPHA)

    def draw(self):
        return self.surface



class Rectangle(Drawable):
    def __init__(self, x, y, width, height, border_radius):
        super().__init__(x, y, width, height)

        self.border_radius = border_radius
        self.pre_generate()

    def pre_generate(self):
        pygame.draw.rect(self.surface, (255, 0, 0), (0, 0, self.width, self.height), border_radius=self.border_radius)

