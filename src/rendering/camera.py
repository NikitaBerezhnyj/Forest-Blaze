MAX_TILE = 64
ZOOM_STEP = 1.25


def fit(grid, area):
    size = max(1, min(area.width // grid.cols, area.height // grid.rows))
    return size, area.x + (area.width - size * grid.cols) // 2, area.y + (area.height - size * grid.rows) // 2


class Camera:
    def __init__(self, grid):
        self.grid = grid
        self.zoom = 1.0

    def resize(self, view, cover_top, cover_bottom):
        self.view = view
        self.cover_top = cover_top
        self.cover_bottom = cover_bottom
        self.base = fit(self.grid, view)[0]
        self.reset()

    def set_cover(self, top, bottom):
        self.cover_top = top
        self.cover_bottom = bottom
        self.move(0, 0)

    def reset(self):
        self.zoom = 1.0
        self.size, self.left, self.top = fit(self.grid, self.view)

    def zoom_by(self, notches, anchor):
        max_zoom = max(1.0, MAX_TILE / self.base)
        self.zoom = max(1.0, min(max_zoom, self.zoom * ZOOM_STEP ** notches))
        size = round(self.base * self.zoom)
        scale = size / self.size
        self.left = round(anchor[0] - (anchor[0] - self.left) * scale)
        self.top = round(anchor[1] - (anchor[1] - self.top) * scale)
        self.size = size
        self.move(0, 0)

    def move(self, dx, dy):
        if self.size == self.base:
            self.size, self.left, self.top = fit(self.grid, self.view)
            return
        self.left = self._clamp(self.left + dx, self.size * self.grid.cols, self.view.width, 0, 0)
        self.top = self._clamp(
            self.top + dy, self.size * self.grid.rows, self.view.height, self.cover_top, self.cover_bottom
        )

    def _clamp(self, offset, length, view, cover_start, cover_end):
        # The covered strips let an edge of the forest be dragged out from under a floating panel.
        centred = (view - length) // 2
        lowest = min(view - cover_end - length, centred)
        return max(lowest, min(offset, max(cover_start, centred)))
