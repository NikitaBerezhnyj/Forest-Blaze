import pygame

from rendering.sprites import sprites
from simulation.grid import EMPTY, TREE
from ui.theme import MEADOW

FLICKER_MS = 140


def draw_forest(surface, grid, size, left, top):
    surface.fill(MEADOW)
    art = sprites(size)
    trees, flames, burnt = art["tree"], art["fire"], art["burnt"]
    frame = pygame.time.get_ticks() // FLICKER_MS
    width, height = surface.get_size()
    columns = range(max(0, -left // size), min(grid.cols, (width - left) // size + 1))
    rows = range(max(0, -top // size), min(grid.rows, (height - top) // size + 1))

    blits = []
    for x in columns:
        column = grid.cells[x]
        for y in rows:
            state = column[y]
            if state == TREE:
                image = trees[(x * 7 + y * 13) % len(trees)]
            elif state != EMPTY:
                image = flames[(frame + x + y) % len(flames)]
            elif (x, y) in grid.burnt_at:
                image = burnt
            else:
                continue
            blits.append((image, (left + x * size, top + y * size)))
    surface.blits(blits, False)
