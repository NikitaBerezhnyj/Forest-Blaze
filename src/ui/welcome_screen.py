import pygame

from rendering.renderer import draw_forest
from simulation.grid import Grid
from simulation.rules import Simulation
from ui.theme import FLAME, INK, INK_SOFT, PARCHMENT, PARCHMENT_DARK, PINE, button, px, text

SIZES = (("Small", 1000), ("Medium", 2500), ("Large", 5000), ("Huge", 10000))
DENSITIES = (0, 0.3, 0.5, 0.7)

BACKDROP_TILE = 32
BACKDROP_PARAMS = {"p_grow": 0.02, "p_lightning": 0.25, "p_spread": 0.2}
BACKDROP_STEP_SECONDS = 0.18

PANEL_WIDTH = 480
MARGIN = 56
CONTENT_WIDTH = PANEL_WIDTH - MARGIN * 2
CONTENT_HEIGHT = 720
BUTTON_GAP = 8


class WelcomeScreen:
    def __init__(self, width, height):
        self.selected_size = 1
        self.selected_density = 2
        self.resize(width, height)

    def resize(self, width, height):
        self.panel = pygame.Rect(0, 0, px(PANEL_WIDTH), height)
        self.backdrop = Grid((width - px(PANEL_WIDTH)) // px(BACKDROP_TILE) + 1, height // px(BACKDROP_TILE) + 1, 0.55)
        self.simulation = Simulation(self.backdrop, BACKDROP_PARAMS)
        for _ in range(12):
            self.simulation.step()
        self.pending_seconds = 0.0

        self.top = (height - px(CONTENT_HEIGHT)) // 2
        option_width = (px(CONTENT_WIDTH) - px(BUTTON_GAP) * 3) // 4

        def row(y):
            return [
                pygame.Rect(px(MARGIN) + i * (option_width + px(BUTTON_GAP)), self.top + px(y), option_width, px(46))
                for i in range(4)
            ]

        self.size_btns = row(394)
        self.density_btns = row(490)
        self.start_btn = pygame.Rect(px(MARGIN), self.top + px(600), px(CONTENT_WIDTH), px(64))

    def update(self, seconds):
        self.pending_seconds += seconds
        if self.pending_seconds >= BACKDROP_STEP_SECONDS:
            self.pending_seconds = 0.0
            self.simulation.step()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            return True

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, btn in enumerate(self.size_btns):
                if btn.collidepoint(event.pos):
                    self.selected_size = i
            for i, btn in enumerate(self.density_btns):
                if btn.collidepoint(event.pos):
                    self.selected_density = i
            return self.start_btn.collidepoint(event.pos)

        return False

    def draw(self, surface):
        draw_forest(surface, self.backdrop, px(BACKDROP_TILE), px(PANEL_WIDTH), 0)
        surface.fill(PARCHMENT, self.panel)

        top = self.top
        text(surface, "Forest", 92, INK, "ExtraBold", topleft=(px(MARGIN), top + px(48)))
        text(surface, "Blaze", 92, FLAME, "ExtraBold", topleft=(px(MARGIN), top + px(132)))
        text(surface, "Trees grow, lightning strikes,", 24, INK_SOFT, topleft=(px(MARGIN + 2), top + px(258)))
        text(surface, "fire spreads. Watch what happens.", 24, INK_SOFT, topleft=(px(MARGIN + 2), top + px(288)))

        for heading, buttons in (("Forest size", self.size_btns), ("Trees at the start", self.density_btns)):
            text(surface, heading, 20, INK, "Bold", bottomleft=(px(MARGIN), buttons[0].y - px(8)))

        for i, ((name, _), btn) in enumerate(zip(SIZES, self.size_btns)):
            fill, color = self._colors(i == self.selected_size)
            button(surface, btn, name, fill=fill, color=color, size=20)

        for i, (density, btn) in enumerate(zip(DENSITIES, self.density_btns)):
            fill, color = self._colors(i == self.selected_density)
            button(surface, btn, f"{density:.0%}", fill=fill, color=color, size=20)

        button(surface, self.start_btn, "Start forest", fill=FLAME, size=30)

    def _colors(self, selected):
        return (PINE, PARCHMENT) if selected else (PARCHMENT_DARK, INK)

    def get_settings(self):
        return {"tile_budget": SIZES[self.selected_size][1], "tree_density": DENSITIES[self.selected_density]}
