from functools import lru_cache

import pygame

from ui.theme import CHAR, FIRE_GLOW, FLAME, FLAME_CORE, PINE, PINE_DARK, PINE_LIGHT, SCORCH, TRUNK

CANVAS = 64
SHAPES_FROM_PX = 6


def _canvas():
    return pygame.Surface((CANVAS, CANVAS), pygame.SRCALPHA)


def _tree(color):
    sprite = _canvas()
    pygame.draw.rect(sprite, TRUNK, (27, 48, 10, 16))
    pygame.draw.polygon(sprite, color, [(32, 2), (52, 30), (12, 30)])
    pygame.draw.polygon(sprite, color, [(32, 16), (60, 52), (4, 52)])
    return sprite


def _on_ground(color, shape):
    tile = _canvas()
    pygame.draw.rect(tile, color, (0, 0, CANVAS, CANVAS), border_radius=14)
    tile.blit(shape, (0, 0))
    return tile


def _flame(lean):
    sprite = _canvas()
    outer = [(32 + lean, 0), (46, 20), (56, 12), (60, 40), (50, 60), (32, 64), (14, 60), (4, 40), (12, 20), (22, 28)]
    inner = [(32 - lean, 22), (44, 42), (42, 56), (32, 60), (22, 56), (20, 42)]
    pygame.draw.polygon(sprite, FLAME, outer)
    pygame.draw.polygon(sprite, FLAME_CORE, inner)
    return sprite


def _stump():
    sprite = _canvas()
    pygame.draw.polygon(sprite, CHAR, [(22, 60), (24, 30), (30, 38), (36, 24), (42, 34), (42, 60)])
    pygame.draw.line(sprite, CHAR, (12, 60), (52, 60), 8)
    return sprite


@lru_cache(maxsize=16)
def sprites(size):
    if size < SHAPES_FROM_PX:
        def block(color):
            surface = pygame.Surface((size, size))
            surface.fill(color)
            return surface

        return {"tree": [block(PINE_DARK)], "fire": [block(FLAME)], "stump": block(SCORCH)}

    def fit(sprite):
        return pygame.transform.smoothscale(sprite, (size, size))

    return {
        "tree": [fit(_tree(color)) for color in (PINE_DARK, PINE, PINE_LIGHT)],
        "fire": [fit(_on_ground(FIRE_GLOW, _flame(lean))) for lean in (-8, 8)],
        "stump": fit(_on_ground(SCORCH, _stump())),
    }
