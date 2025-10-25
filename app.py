from view import View
from drawable import Rectangle
from popup import Popup
import pygame

pygame.init()

class App:
    def __init__(self):
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("ProjectTri")

        self.view_surface = pygame.Surface((self.screen.get_width(), self.screen.get_height() - 50))
        self.view = View(self.view_surface)
        self.popups = []

        self.running = False
        self.is_panning = False

    def render(self):
        self.view.render()

        self.screen.fill((255, 255, 255))
        self.screen.blit(self.view_surface, (0, 50))

        for popup in self.popups:
            popup.draw()


    def run(self):
        self.running = True

        # Testing

        def optionA(arg):
            print(f"Called optionA with: {arg}")

        self.popups.append(
            Popup(self.screen, "Select An Option", {"Option A": (optionA, "AHHHHH"), "Option B": (optionA, "Jokes on u this is option B")})
        )

        # End Testing

        while self.running:
            mx, my = pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 3:
                        if len(self.popups) == 0:
                            if my > 50:  # Not in top bar
                                self.is_panning = True


                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 3:
                        if self.is_panning:
                            self.is_panning = False


                if event.type == pygame.MOUSEMOTION:
                    if self.is_panning:
                        self.view.pan(-event.rel[0], -event.rel[1])

                if event.type == pygame.MOUSEWHEEL:
                    if len(self.popups) == 0:
                        if event.y > 0:
                            self.view.zoom_in()
                        else:
                            self.view.zoom_out()

            self.render()
            pygame.display.flip()


if __name__ == "__main__":
    app = App()
    app.run()