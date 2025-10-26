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

    def popup(self, popup):
        self.popups.append(popup)

    def new_project(self):
        pass


    def load_project(self):
        def fuck_you():
            raise NotImplementedError

        self.popup(
            Popup(
                self.screen,
                "Project loading is not implemented.\n(Its not important)",
                {"Ok, My Bad": (fuck_you, ())}

            )
        )

    def render(self):
        self.view.render()

        self.screen.fill((255, 255, 255))
        self.screen.blit(self.view_surface, (0, 50))

        for popup in self.popups:
            if not popup.open:
                self.popups.remove(popup)

            popup.draw()


    def run(self):
        self.running = True

        self.popup(
            Popup(
                self.screen,
                "What would you like to do?",
                {
                    "New": (self.new_project, ()),
                    "Load": (self.load_project, ()),
                }
            )
        )

        while self.running:
            mx, my = pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if len(self.popups) == 0:
                        if event.button == 3:
                                if my > 50:  # Not in top bar
                                    self.is_panning = True


                    else:
                        current_popup = self.popups[-1]

                        if event.button == 1:
                            current_popup.click(mx, my)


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