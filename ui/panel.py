import pygame
from config import COLOR_UI_BG
from ui.slider import Slider

PARAM_NAMES = {
    "p_grow": "Tree Growth",
    "p_lightning": "Lightning Chance",
    "p_spread": "Fire Spread",
    "sim_speed": "Simulation Speed"
}

class UIPanel:
    def __init__(self, x, width, params):
        self.rect = pygame.Rect(x, 0, width, 700)
        self.font_title = pygame.font.SysFont(None, 36)
        self.font = pygame.font.SysFont(None, 22)
        
        self.sliders = [
            Slider(x + 20, 120, width - 40, 0.0, 0.1, params["p_grow"], "p_grow"),
            Slider(x + 20, 200, width - 40, 0.0, 0.1, params["p_lightning"], "p_lightning"),
            Slider(x + 20, 280, width - 40, 0.0, 1.0, params["p_spread"], "p_spread"),
            Slider(x + 20, 360, width - 40, 1, 60, params.get("sim_speed", 60), "sim_speed"),
        ]
        
        self.reset_btn = pygame.Rect(x + 60, 440, width - 120, 40)
        self.defaults = params.copy()

    def handle_event(self, event):
        for s in self.sliders:
            s.handle_event(event)

        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.reset_btn.collidepoint(event.pos):
                for s in self.sliders:
                    s.value = self.defaults[s.label]

    def draw(self, surface):
        pygame.draw.rect(surface, COLOR_UI_BG, self.rect)
        
        title = self.font_title.render("Forest Simulation", True, (240, 240, 240))
        surface.blit(title, (self.rect.x + 20, 40))
        
        for s in self.sliders:
            label = PARAM_NAMES.get(s.label, s.label)
            s.draw(surface, self.font, label)
        
        pygame.draw.rect(surface, (80, 80, 80), self.reset_btn, border_radius=6)
        txt = self.font.render("Reset", True, (230, 230, 230))
        surface.blit(txt, txt.get_rect(center=self.reset_btn.center))

    def get_params(self):
        return {s.label: s.value for s in self.sliders}
