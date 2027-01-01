import pygame

from rendering.sprites import sprites
from simulation.grid import FIRE, TREE
from ui.slider import Slider
from ui.theme import FLAME, FLAME_TEXT, PARCHMENT, PINE, button, px, text

EDGE = 12
DOCK_HEIGHT = 94
DOCK_MAX_WIDTH = 1020
DOCK_PADDING = 24
BUTTON_GAP = 8

SLIDERS = (
    ("p_grow", "Tree growth", 0.0, 0.01, "Chance that an empty tile sprouts a tree each step", lambda v: f"{v:.2%}"),
    ("p_lightning", "Lightning", 0.0, 0.1, "Chance of one lightning strike each step", lambda v: f"{v:.1%}"),
    ("p_spread", "Fire spread", 0.0, 1.0, "Chance that fire jumps to a neighbouring tree", lambda v: f"{v:.0%}"),
    ("sim_speed", "Speed", 1, 120, "Simulation steps per second", lambda v: f"{v:.0f} steps/s"),
)
BUTTONS = (("zoom_out", 48), ("zoom_in", 48), ("pause", 110), ("reset", 90), ("menu", 90), ("hide", 104))


def _card(surface, rect):
    card = pygame.Surface(rect.size, pygame.SRCALPHA)
    pygame.draw.rect(card, (*PARCHMENT, 240), card.get_rect(), border_radius=px(14))
    surface.blit(card, rect)


class UIPanel:
    def __init__(self, params):
        self.defaults = dict(params)
        self.sliders = [
            Slider(key, label, low, high, params[key], hint, format_value)
            for key, label, low, high, hint, format_value in SLIDERS
        ]
        self.paused = False
        self.hidden = False
        self.exit_requested = False

    def resize(self, width, height):
        dock_width = min(px(DOCK_MAX_WIDTH), width - px(EDGE) * 2)
        self.dock = pygame.Rect(
            (width - dock_width) // 2, height - px(EDGE) - px(DOCK_HEIGHT), dock_width, px(DOCK_HEIGHT)
        )
        self.stats = pygame.Rect(px(EDGE), px(EDGE), px(390), px(52))

        slider_width = (dock_width - px(DOCK_PADDING) * (len(self.sliders) + 1)) // len(self.sliders)
        for i, slider in enumerate(self.sliders):
            x = self.dock.x + px(DOCK_PADDING) + i * (slider_width + px(DOCK_PADDING))
            slider.rect.update(x, self.dock.y + px(62), slider_width, px(8))

        self.buttons = {}
        right = width - px(EDGE)
        for name, button_width in reversed(BUTTONS):
            self.buttons[name] = pygame.Rect(right - px(button_width), px(EDGE), px(button_width), px(48))
            right -= px(button_width) + px(BUTTON_GAP)
        self.show_btn = pygame.Rect(width - px(EDGE) - px(200), px(EDGE), px(200), px(48))

    @property
    def top_cover(self):
        return 0 if self.hidden else self.stats.bottom

    @property
    def bottom_cover(self):
        return 0 if self.hidden else px(DOCK_HEIGHT) + px(EDGE)

    def toggle_hidden(self):
        self.hidden = not self.hidden
        for slider in self.sliders:
            slider.dragging = slider.hovered = False

    def covers(self, pos):
        if self.hidden:
            return self.show_btn.collidepoint(pos)
        return any(rect.collidepoint(pos) for rect in (self.dock, self.stats, *self.buttons.values()))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.paused = not self.paused
            elif event.key == pygame.K_h:
                self.toggle_hidden()

        clicked = event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
        if self.hidden:
            if clicked and self.show_btn.collidepoint(event.pos):
                self.toggle_hidden()
            return

        for slider in self.sliders:
            slider.handle_event(event)

        if clicked:
            if self.buttons["hide"].collidepoint(event.pos):
                self.toggle_hidden()
            elif self.buttons["pause"].collidepoint(event.pos):
                self.paused = not self.paused
            elif self.buttons["reset"].collidepoint(event.pos):
                for slider in self.sliders:
                    slider.value = self.defaults[slider.key]
            elif self.buttons["menu"].collidepoint(event.pos):
                self.exit_requested = True

    def draw(self, surface, grid):
        if self.hidden:
            button(surface, self.show_btn, "Show controls (H)", fill=PARCHMENT, size=20)
            return

        self._draw_stats(surface, grid)

        button(surface, self.buttons["zoom_out"], "\u2212", fill=PARCHMENT, size=30)
        button(surface, self.buttons["zoom_in"], "+", fill=PARCHMENT, size=30)
        if self.paused:
            button(surface, self.buttons["pause"], "Resume", fill=FLAME)
        else:
            button(surface, self.buttons["pause"], "Pause", fill=PARCHMENT)
        button(surface, self.buttons["reset"], "Reset", fill=PARCHMENT)
        button(surface, self.buttons["menu"], "Menu", fill=PARCHMENT)
        button(surface, self.buttons["hide"], "Hide (H)", fill=PARCHMENT)

        _card(surface, self.dock)
        for slider in self.sliders:
            slider.draw(surface)
        for slider in self.sliders:
            if slider.hovered and not slider.dragging:
                slider.draw_hint(surface, self.dock.y - px(8))

    def _draw_stats(self, surface, grid):
        _card(surface, self.stats)
        x, middle = self.stats.x + px(14), self.stats.centery
        total = grid.cols * grid.rows
        art = sprites(px(28))
        for image, label, state, color in (
            (art["tree"][1], "Trees", TREE, PINE),
            (art["fire"][0], "Burning", FIRE, FLAME_TEXT),
        ):
            surface.blit(image, image.get_rect(midleft=(x, middle)))
            share = grid.count(state) / total
            x = text(surface, f"{label} {share:.1%}", 24, color, "Bold", midleft=(x + px(36), middle)).right + px(22)

    def get_params(self):
        return {slider.key: slider.value for slider in self.sliders}
