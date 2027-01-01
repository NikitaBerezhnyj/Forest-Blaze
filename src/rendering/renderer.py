import pygame

from rendering.sprites import sprites
from simulation.grid import EMPTY, TREE
from ui.theme import MEADOW

FLICKER_MS = 140


def draw_forest(surface, grid, area):
    surface.fill(MEADOW, area)
    size = max(1, min(area.width // grid.cols, area.height // grid.rows))
    left = area.x + (area.width - size * grid.cols) // 2
    top = area.y + (area.height - size * grid.rows) // 2
    art = sprites(size)
    trees, flames, stump = art["tree"], art["fire"], art["stump"]
    frame = pygame.time.get_ticks() // FLICKER_MS

    blits = []
    for x, column in enumerate(grid.cells):
        for y, state in enumerate(column):
            if state == TREE:
                image = trees[(x * 7 + y * 13) % len(trees)]
            elif state != EMPTY:
                image = flames[(frame + x + y) % len(flames)]
            elif (x, y) in grid.burnt_at:
                image = stump
            else:
                continue
            blits.append((image, (left + x * size, top + y * size)))
    surface.blits(blits, False)
