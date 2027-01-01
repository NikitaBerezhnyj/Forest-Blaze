import sys
from functools import lru_cache
from pathlib import Path

import pygame

MEADOW = (143, 170, 98)
SCORCH = (128, 108, 78)
PINE_DARK = (29, 59, 34)
PINE = (44, 90, 45)
PINE_LIGHT = (70, 122, 58)
TRUNK = (74, 52, 34)
FLAME = (245, 98, 20)
FLAME_CORE = (255, 214, 77)
FLAME_TEXT = (168, 62, 6)
CHAR = (42, 36, 32)
PARCHMENT = (244, 239, 226)
PARCHMENT_DARK = (222, 213, 191)
TRACK = (207, 198, 174)
INK = (42, 36, 32)
INK_SOFT = (92, 82, 70)

ASSET_DIR = Path(__file__).resolve().parent.parent / "assets"
FONT_DIR = ASSET_DIR / "fonts"
# A packaged build holds the fonts and the icon in one assets folder; the repository keeps them apart.
ICON_DIR = ASSET_DIR if getattr(sys, "frozen", False) else ASSET_DIR.parents[1] / "assets"
ICON_PATH = ICON_DIR / "icon" / "icon.png"


_scale = 1.0


def set_scale(scale):
    global _scale
    _scale = scale


def px(value):
    return round(value * _scale)


@lru_cache(maxsize=None)
def _load_font(size, weight):
    return pygame.font.Font(str(FONT_DIR / f"AlegreyaSans-{weight}.ttf"), size)


def font(size, weight="Regular"):
    return _load_font(px(size), weight)


@lru_cache(maxsize=None)
def app_icon(size, radius=0):
    icon = pygame.transform.smoothscale(pygame.image.load(str(ICON_PATH)), (size, size))
    if radius:
        mask = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.rect(mask, "white", mask.get_rect(), border_radius=radius)
        icon.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    return icon


def text(surface, content, size, color, weight="Regular", **anchor):
    image = font(size, weight).render(content, True, color)
    rect = image.get_rect(**anchor)
    surface.blit(image, rect)
    return rect


def button(surface, rect, label, fill=PARCHMENT_DARK, color=INK, size=22):
    if rect.collidepoint(pygame.mouse.get_pos()):
        fill = tuple(min(255, channel + 14) for channel in fill)
    pygame.draw.rect(surface, fill, rect, border_radius=px(8))
    text(surface, label, size, color, "Bold", center=rect.center)
