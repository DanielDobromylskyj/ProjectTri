import pygame


class View:
    BACKGROUND_COLOUR = (200, 200, 200)
    DOT_COLOUR = (30, 30, 30)

    def __init__(self, surface, zoom=1.0, min_zoom=0.5, max_zoom=5.0, zoom_step=0.1, grid_spacing=20):
        self.surface = surface
        self.width, self.height = surface.get_size()

        # View controls
        self.zoom = zoom
        self.min_zoom = min_zoom
        self.max_zoom = max_zoom
        self.zoom_step = zoom_step

        self.offset = [0, 0]  # in pixels (world-space offset)
        self.grid_spacing = grid_spacing

        self.drawables = []

    def add_drawable(self, drawable) -> int:
        """ Adds a drawable and returns its index"""
        self.drawables.append(drawable)
        return len(self.drawables) - 1

    def delete_drawable(self, drawable_index):
        """ Removes a drawable, replaces it with a None type"""
        self.drawables.pop(drawable_index)
        self.drawables.insert(drawable_index, None)

    def set_drawable_xy(self, drawable_index, xy):
        parent = self.drawables[drawable_index]

        dx, dy = xy[0] - parent.x, xy[1] - parent.y
        parent.x, parent.y = xy

        for child in self.drawables:
            if child is None:
                continue

            if child == parent:
                continue

            if child.anchor == parent:
                self.set_drawable_xy(child, (child.x + dx, child.y + dy))


    def zoom_in(self):
        self.zoom = min(self.max_zoom, self.zoom + self.zoom_step)

    def zoom_out(self):
        self.zoom = max(self.min_zoom, self.zoom - self.zoom_step)

    def pan(self, dx, dy):
        """ Pan the view by dx, dy in screen space. """
        self.offset[0] += dx / self.zoom
        self.offset[1] += dy / self.zoom

    def world_to_screen(self, wx, wy):
        """ Convert world coords to screen coords. """
        sx = (wx - self.offset[0]) * self.zoom + self.width / 2
        sy = (wy - self.offset[1]) * self.zoom + self.height / 2
        return sx, sy

    def screen_to_world(self, sx, sy):
        """ Convert screen coords to world coords. """
        wx = (sx - self.width / 2) / self.zoom + self.offset[0]
        wy = (sy - self.height / 2) / self.zoom + self.offset[1]
        return wx, wy

    def render(self):
        self.surface.fill(self.BACKGROUND_COLOUR)

        self._draw_grid()

        for drawable in self.drawables:
            if drawable is None:
                continue

            self._draw_drawable(drawable)

    def _draw_grid(self):
        """Draws a zoomed and panned dot grid."""
        world_origin_x, world_origin_y = self.screen_to_world(0, 0)

        start_x = world_origin_x - (world_origin_x % self.grid_spacing)
        start_y = world_origin_y - (world_origin_y % self.grid_spacing)

        # Draw grid dots
        x = start_x
        while True:
            sx, _ = self.world_to_screen(x, 0)

            if sx > self.width:
                break

            y = start_y
            while True:
                _, sy = self.world_to_screen(0, y)
                if sy > self.height:
                    break

                pygame.draw.circle(self.surface, self.DOT_COLOUR, (int(sx), int(sy)), 2)

                y += self.grid_spacing
            x += self.grid_spacing

    def _draw_drawable(self, drawable):
        """Draw a drawable with zoom and pan applied."""
        surf = drawable.draw()
        sw, sh = surf.get_size()
        tw, th = int(sw * self.zoom), int(sh * self.zoom)

        scaled = pygame.transform.scale(surf, (tw, th))

        sx, sy = self.world_to_screen(drawable.x, drawable.y)
        sx -= tw / 2
        sy -= th / 2

        self.surface.blit(scaled, (sx, sy))
