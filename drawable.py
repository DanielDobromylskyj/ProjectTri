import pygame

class Drawable:
    def __init__(self, x, y, width, height, anchor=None):
        self.x, self.y = x, y
        self.width, self.height = width, height
        self.anchor = anchor
        self.click_data = (None, None, None)

        self.surface = pygame.Surface((self.width, self.height), flags=pygame.SRCALPHA)


    def bind_on_click(self, function, *args, **kwargs):
        self.click_data = (function, args, kwargs)

    def call_click(self):
        func, args, kwargs = self.click_data
        func(*args, **kwargs)

    def draw(self):
        return self.surface



class Rectangle(Drawable):
    def __init__(self, x, y, width, height, colour, border_radius, **kwargs):
        super().__init__(x, y, width, height, **kwargs)

        self.border_radius = border_radius
        self.colour = colour
        self.pre_generate()

    def pre_generate(self):
        pygame.draw.rect(self.surface, self.colour, (0, 0, self.width, self.height), border_radius=self.border_radius)


