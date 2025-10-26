import uuid
import pygame

from view import View
from drawable import Rectangle, Text
from popup import Popup, InputPopup

pygame.init()


# todo list
# todo - Make it so nodes have a % Completed, calculated by how many children are marked as completed.
# todo - Make it so a node can be marked as completed (Only if it has a Parent)


class Node:
    def __init__(self, view, parent, x, y, title: str, status=""):
        self.view = view
        self.parent = parent
        self.children = []

        self.title = title
        self.status = status

        self.node_id = None
        self.inside_id = None
        self.title_id = None
        self.connection_id = None

        self.width = 200
        self.height = 100

        self.x = x
        self.y = y

        self.__setup()

    def add_child(self, child):
        """ This node was busy... """
        self.children.append(child)

    def __get_colour(self):
        match self.status:
            case _:
                return 30, 110, 30

    def __setup(self):
        background = Rectangle(self.x, self.y, self.width, self.height, self.__get_colour(), 10)
        self.node_id = self.view.add_drawable(background)

        inside_fill = Rectangle(self.x, self.y, self.width-2, self.height-2, (250, 250, 250), 10, anchor=background)
        self.inside_id = self.view.add_drawable(inside_fill)

        title = Text(self.x, self.y - 30, self.title, 20, (0, 0, 0), anchor=background)
        self.title_id = self.view.add_drawable(title)

    def move(self, xy):
        self.view.set_drawable_xy(self.node_id, xy)


class App:
    def __init__(self):
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("ProjectTri")

        self.view_surface = pygame.Surface((self.screen.get_width(), self.screen.get_height() - 50))
        self.view = View(self.view_surface)
        self.popups = []

        self.running = False
        self.is_panning = False

        # Project Information
        self.project_name = ""
        self.tree = {}

        self.selected = None

    def popup(self, popup):
        self.popups.append(popup)

    @staticmethod
    def __generate_uuid():
        return str(uuid.uuid4())

    def create_node(self, x, y, text, parent=None, internal_name="Node"):
        node = Node(self.view, parent, x, y, text)
        self.tree[f"{self.__generate_uuid()}:{internal_name}"] = node

    def setup_skeleton_project(self):
        self.create_node(0, 0, self.project_name, None, internal_name=self.project_name)

    def new_project(self):
        def on_project_name(project_name):
            self.project_name = project_name
            pygame.display.set_caption(f"ProjectTri - {project_name}")

            self.popup(
                Popup(
                    self.screen,
                    "Do you want to setup a skeleton project?",
                    {
                        "Yes": (self.setup_skeleton_project, ()),
                        "No": (lambda : None, ()),
                    }
                )
            )

        self.popup(
            InputPopup(
                self.screen,
                "Enter Your Project Name:",
                function_call=on_project_name
            )
        )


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

                if event.type == pygame.KEYDOWN:
                    if len(self.popups) == 0:
                        pass
                    else:
                        current_popup = self.popups[-1]
                        current_popup.key(event)

            self.render()
            pygame.display.flip()


if __name__ == "__main__":
    app = App()
    app.run()