import pygame

from config import BOTTOM_BAR_HEIGHT, TOP_BAR_HEIGHT
from simulation.grid import FIRE, TREE
from ui.slider import Slider
from ui.theme import FLAME, FLAME_TEXT, INK, PARCHMENT, PINE, button, text
from rendering.sprites import sprites

MARGIN = 28

SLIDERS = (
    ("p_grow", "Tree growth", 0.0, 0.01, "Chance that an empty tile sprouts a tree each step", lambda v: f"{v:.2%}"),
    ("p_lightning", "Lightning", 0.0, 0.1, "Chance of one lightning strike each step", lambda v: f"{v:.1%}"),
    ("p_spread", "Fire spread", 0.0, 1.0, "Chance that fire jumps to a neighbouring tree", lambda v: f"{v:.0%}"),
    ("sim_speed", "Speed", 1, 120, "Simulation steps per second", lambda v: f"{v:.0f} steps/s"),
)


class UIPanel:
    def __init__(self, params):
        self.defaults = dict(params)
        self.sliders = [
            Slider(key, label, low, high, params[key], hint, format_value)
            for key, label, low, high, hint, format_value in SLIDERS
        ]
        self.paused = False
        self.exit_requested = False

    def resize(self, width, height):
        self.top = pygame.Rect(0, 0, width, TOP_BAR_HEIGHT)
        self.bottom = pygame.Rect(0, height - BOTTOM_BAR_HEIGHT, width, BOTTOM_BAR_HEIGHT)

        slider_width = (width - MARGIN * (len(self.sliders) + 1)) // len(self.sliders)
        for i, slider in enumerate(self.sliders):
            slider.rect.update(MARGIN + i * (slider_width + MARGIN), self.bottom.y + 68, slider_width, 8)

        self.menu_btn = pygame.Rect(width - MARGIN - 96, 14, 96, 44)
        self.reset_btn = pygame.Rect(self.menu_btn.x - 12 - 96, 14, 96, 44)
        self.pause_btn = pygame.Rect(self.reset_btn.x - 12 - 116, 14, 116, 44)

    def handle_event(self, event):
        for slider in self.sliders:
            slider.handle_event(event)

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            self.paused = not self.paused

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.pause_btn.collidepoint(event.pos):
                self.paused = not self.paused
            elif self.reset_btn.collidepoint(event.pos):
                for slider in self.sliders:
                    slider.value = self.defaults[slider.key]
            elif self.menu_btn.collidepoint(event.pos):
                self.exit_requested = True

    def draw(self, surface, grid):
        surface.fill(PARCHMENT, self.top)
        surface.fill(PARCHMENT, self.bottom)
        middle = self.top.centery

        x = text(surface, "Forest Blaze", 36, INK, "ExtraBold", midleft=(MARGIN, middle)).right + 28
        total = grid.cols * grid.rows
        art = sprites(28)
        for image, label, state, color in (
            (art["tree"][1], "Trees", TREE, PINE),
            (art["fire"][0], "Burning", FIRE, FLAME_TEXT),
        ):
            surface.blit(image, image.get_rect(midleft=(x, middle)))
            share = grid.count(state) / total
            x = text(surface, f"{label} {share:.1%}", 26, color, "Bold", midleft=(x + 36, middle)).right + 24

        if self.paused:
            button(surface, self.pause_btn, "Resume", fill=FLAME)
        else:
            button(surface, self.pause_btn, "Pause")
        button(surface, self.reset_btn, "Reset")
        button(surface, self.menu_btn, "Menu")

        for slider in self.sliders:
            slider.draw(surface)
        for slider in self.sliders:
            if slider.hovered and not slider.dragging:
                slider.draw_hint(surface, self.bottom.y - 8)

    def get_params(self):
        return {slider.key: slider.value for slider in self.sliders}
