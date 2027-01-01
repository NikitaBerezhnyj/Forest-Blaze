import pygame

from config import (
    BG_BUTTON,
    BUTTON_HEIGHT,
    COLOR_ACCENT,
    COLOR_DANGER,
    COLOR_UI_BG,
    RADIUS_MD,
    SLIDER_HANDLE_RADIUS,
    SLIDER_TRACK_HEIGHT,
    SPACE_LG,
    SPACE_MD,
    SPACE_SM,
    TEXT_PRIMARY,
)
from ui.slider import Slider
from ui.stats import Stats

SLIDERS = (
    ("p_grow", "Tree Growth", 0.0, 0.1, "Probability of empty cell growing a tree"),
    ("p_lightning", "Lightning Chance", 0.0, 0.1, "Chance of random lightning strike per step"),
    ("p_spread", "Fire Spread", 0.0, 1.0, "Probability of fire spreading to neighbor"),
    ("sim_speed", "Simulation Speed", 1, 120, "Simulation speed (steps per second)"),
)


class UIPanel:
    def __init__(self, params):
        self.defaults = dict(params)
        self.sliders = [
            Slider(key, label, low, high, params[key], tooltip)
            for key, label, low, high, tooltip in SLIDERS
        ]
        self.stats = Stats()
        self.paused = False
        self.exit_requested = False

    def resize(self, x, width, height):
        self.rect = pygame.Rect(x, 0, width, height)
        self.font_title = pygame.font.SysFont(None, max(28, min(36, width // 8)))
        self.font = pygame.font.SysFont(None, max(18, min(22, width // 14)))
        self.padding = max(SPACE_MD, min(SPACE_LG, width // 16))

        left = x + self.padding
        content_width = width - self.padding * 2

        self.stats.position = (left, self.padding + self.font_title.get_height() + SPACE_SM)

        stats_height = max(140, min(160, height // 4))
        sliders_top = SPACE_LG + stats_height + SPACE_LG
        slider_step = SLIDER_TRACK_HEIGHT + SLIDER_HANDLE_RADIUS * 2 + self.font.get_height() + SPACE_SM
        for i, slider in enumerate(self.sliders):
            slider.rect.update(left, sliders_top + i * slider_step, content_width, SLIDER_TRACK_HEIGHT)

        exit_y = height - BUTTON_HEIGHT - self.padding
        action_y = exit_y - BUTTON_HEIGHT - SPACE_MD
        button_width = (content_width - SPACE_MD) // 2

        self.exit_btn = pygame.Rect(left, exit_y, content_width, BUTTON_HEIGHT)
        self.pause_btn = pygame.Rect(left, action_y, button_width, BUTTON_HEIGHT)
        self.reset_btn = pygame.Rect(left + button_width + SPACE_MD, action_y, button_width, BUTTON_HEIGHT)

    def handle_event(self, event):
        for slider in self.sliders:
            slider.handle_event(event)

        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.pause_btn.collidepoint(event.pos):
                self.paused = not self.paused

            if self.reset_btn.collidepoint(event.pos):
                for slider in self.sliders:
                    slider.value = self.defaults[slider.key]

            if self.exit_btn.collidepoint(event.pos):
                self.exit_requested = True

    def draw(self, surface, grid):
        pygame.draw.rect(surface, COLOR_UI_BG, self.rect)

        title = self.font_title.render("Forest Blaze", True, TEXT_PRIMARY)
        surface.blit(title, (self.rect.x + self.padding, self.padding))

        self.stats.draw(surface, grid)

        for slider in self.sliders:
            slider.draw(surface, self.font)

        pause_color = COLOR_DANGER if self.paused else COLOR_ACCENT
        self._draw_button(surface, self.pause_btn, pause_color, "Resume" if self.paused else "Pause")
        self._draw_button(surface, self.reset_btn, BG_BUTTON, "Reset")
        self._draw_button(surface, self.exit_btn, COLOR_DANGER, "Exit to Menu")

        for slider in self.sliders:
            if slider.hovered:
                slider.draw_tooltip(surface)

    def _draw_button(self, surface, rect, color, label):
        pygame.draw.rect(surface, color, rect, border_radius=RADIUS_MD)
        text = self.font.render(label, True, TEXT_PRIMARY)
        surface.blit(text, text.get_rect(center=rect.center))

    def get_params(self):
        return {slider.key: slider.value for slider in self.sliders}
