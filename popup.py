import string

import pygame


class Popup:
    def __init__(self, screen, text: str, options: dict, width_percent=0.6, height_percent=0.4):
        self.screen = screen

        self.width = self.screen.get_width() * width_percent
        self.height = self.screen.get_height() * height_percent

        self.offset = self.screen.get_width() // 2 - self.width // 2, self.screen.get_height() // 2 - self.height // 2

        # Title / text
        self.font = pygame.font.SysFont('monospace', 20)
        self.text_rect = self.__render_text(text) #self.font.render(text, True, (0, 0, 0))

        # Options
        self.line_margin = 10

        if len(options) > 0:
            self.options = options
            self.spacing = self.width // (len(self.options) + 1)
            longest_option = max(self.options.keys(), key=lambda key: len(key))
            self.option_width, self.option_height = self.font.render(longest_option, True, (0, 0, 0)).get_size()
            self.option_padding = 4

            self.options_rects = [
                self.font.render(str(option_text), True, (0, 0, 0))
                for option_text in self.options.keys()
            ]

        self.open = True

    def __render_text(self, text):
        lines = [
            self.font.render(line, True, (0, 0, 0))
            for line in text.splitlines()
        ]

        max_width = max(lines, key=lambda line: line.get_width()).get_width()
        max_height = max(lines, key=lambda line: line.get_height()).get_height()

        surface = pygame.Surface((max_width, max_height * len(lines)), pygame.SRCALPHA)

        y = 0
        for i, (line) in enumerate(lines):
            x = surface.get_width() // 2 - line.get_width() // 2

            surface.blit(line, (x, y))

            y += line.get_height()

        return surface


    def draw(self):
        if not self.open:
            return

        pygame.draw.rect(
            self.screen,
            (255, 255, 255),
            (*self.offset, self.width, self.height),
            border_radius=10
        )

        third_height = self.height / 3

        self.screen.blit(self.text_rect, (self.screen.get_width() // 2 - self.text_rect.get_width() // 2, self.offset[1] + third_height - self.text_rect.get_height() // 2))

        pygame.draw.line(
            self.screen,
            (30, 30, 30),
            (self.offset[0] + self.line_margin, self.offset[1] + third_height * 2),
            (self.offset[0] + self.width - self.line_margin, self.offset[1] + third_height * 2),
        )

        self.render_lower()

    def render_lower(self):
        y = self.offset[1] + (self.height * (5 / 6)) - (self.option_height // 2)
        for i, option in enumerate(self.options):
            text_rect = self.options_rects[i]
            x = self.offset[0] + (self.spacing * (i + 1)) - (text_rect.get_width() // 2)

            pygame.draw.rect(
                self.screen,
                (200, 200, 200),
                (x-self.option_padding, y-self.option_padding, self.option_width+self.option_padding*2, self.option_height+self.option_padding*2),
                border_radius=self.option_padding
            )

            pygame.draw.rect(
                self.screen,
                (30, 30, 30),
                (x-self.option_padding, y-self.option_padding, self.option_width+self.option_padding*2, self.option_height+self.option_padding*2),
                border_radius=self.option_padding,
                width=1
            )

            self.screen.blit(text_rect, (x, y))

    def click(self, mx, my):
        y = self.offset[1] + (self.height * (5 / 6)) - (self.option_height // 2)
        for i, option in enumerate(self.options):
            text_rect = self.options_rects[i]
            x = self.offset[0] + (self.spacing * (i + 1)) - (text_rect.get_width() // 2)

            if x - self.option_padding < mx < x + self.option_width + self.option_padding:
                if y - self.option_padding < my < y + self.option_height + self.option_padding:
                    func, args = self.options[option]

                    if type(args) is not tuple:
                        args = (args,)

                    func(*args)

                    self.open = False

    def key(self, event):
        pass


class InputPopup(Popup):
    def __init__(self, screen, text: str, input_data: str=None, function_call=None, width_percent=0.6, height_percent=0.4):
        super().__init__(screen, text, {}, width_percent=width_percent, height_percent=height_percent)

        self.font = pygame.font.SysFont('monospace', 20)
        self.input_field = "" if input_data is None else input_data
        self.function = function_call

    def render_lower(self):
        input_field_text = self.font.render(str(self.input_field), True, (0, 0, 0))

        x = self.offset[0] + (self.width // 2 - input_field_text.get_width() // 2)
        y = self.offset[1] + (self.height * (5 / 6)) - (input_field_text.get_height() // 2)

        self.screen.blit(
            input_field_text,
            (x, y)
        )

    def click(self, mx, my):
        return

    def key(self, event):
        if event.key == pygame.K_RETURN:
            if self.function is not None:
                self.function(self.input_field)
                self.open = False

        if event.key == pygame.K_BACKSPACE and len(self.input_field) > 1:
            self.input_field = self.input_field[:-1]

        if event.unicode in string.printable:
            self.input_field += event.unicode