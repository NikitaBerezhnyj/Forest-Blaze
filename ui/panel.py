import pygame
from config import COLOR_UI_BG, COLOR_ACCENT, UI_PANEL_MIN_WIDTH, UI_PANEL_MAX_WIDTH

from ui.slider import Slider
from ui.stats import Stats

PARAM_NAMES = {
    "p_grow": "Tree Growth",
    "p_lightning": "Lightning Chance",
    "p_spread": "Fire Spread",
    "sim_speed": "Simulation Speed"
}

TOOLTIPS = {
    "p_grow": "Probability of empty cell growing a tree",
    "p_lightning": "Chance of random lightning strike per step",
    "p_spread": "Probability of fire spreading to neighbor",
    "sim_speed": "Simulation speed (steps per second)"
}

class UIPanel:
    def __init__(self, x, width, height, params):
        self.rect = pygame.Rect(x, 0, width, height)
        self.height = height
        
        self.font_title = pygame.font.SysFont(None, max(28, min(36, width // 8)))
        self.font = pygame.font.SysFont(None, max(18, min(22, width // 14)))
        
        self.padding = max(15, min(20, width // 16))
        
        self._create_layout(x, width, height, params)
        
        self.paused = False
        self.defaults = params.copy()
        self.exit_requested = False
    
    def _create_layout(self, x, width, height, params):
        padding = self.padding
        content_width = width - padding * 2
        
        stats_height = max(140, min(160, height // 4.5))
        stats_y = 60
        self.stats = Stats(x + padding, stats_y, content_width, stats_height)
        
        slider_spacing = max(60, min(80, height // 9))
        slider_start_y = stats_y + stats_height + 60
        self.sliders = [
            Slider(x + padding, slider_start_y, content_width, 0.0, 0.1, 
                params["p_grow"], "p_grow", TOOLTIPS["p_grow"]),
            Slider(x + padding, slider_start_y + slider_spacing, content_width, 0.0, 0.1, 
                params["p_lightning"], "p_lightning", TOOLTIPS["p_lightning"]),
            Slider(x + padding, slider_start_y + slider_spacing * 2, content_width, 0.0, 1.0, 
                params["p_spread"], "p_spread", TOOLTIPS["p_spread"]),
            Slider(x + padding, slider_start_y + slider_spacing * 3, content_width, 1, 120, 
                params.get("sim_speed", 60), "sim_speed", TOOLTIPS["sim_speed"]),
        ]
        
        btn_height = max(35, min(40, height // 18))
        btn_spacing = 10
        
        exit_btn_y = height - btn_height - padding
        self.exit_btn = pygame.Rect(x + padding, exit_btn_y, content_width, btn_height)
        
        action_btn_y = exit_btn_y - btn_height - btn_spacing
        btn_width = (content_width - btn_spacing) // 2
        
        self.pause_btn = pygame.Rect(x + padding, action_btn_y, btn_width, btn_height)
        self.reset_btn = pygame.Rect(x + padding + btn_width + btn_spacing, action_btn_y, btn_width, btn_height)
    
    def handle_event(self, event):
        for s in self.sliders:
            s.handle_event(event)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.pause_btn.collidepoint(event.pos):
                self.paused = not self.paused
            
            if self.reset_btn.collidepoint(event.pos):
                for s in self.sliders:
                    s.value = self.defaults[s.label]
            
            if self.exit_btn.collidepoint(event.pos):
                self.exit_requested = True
    
    def draw(self, surface, grid):
        pygame.draw.rect(surface, COLOR_UI_BG, self.rect)
        
        title = self.font_title.render("Forest Blaze", True, (240, 240, 240))
        surface.blit(title, (self.rect.x + self.padding, 40))
        self.stats.draw(surface, grid)
        
        for s in self.sliders:
            label = PARAM_NAMES.get(s.label, s.label)
            s.draw(surface, self.font, label)
        
        pause_color = (180, 60, 60) if self.paused else COLOR_ACCENT
        pygame.draw.rect(surface, pause_color, self.pause_btn, border_radius=6)
        pause_text = "Resume" if self.paused else "Pause"
        txt = self.font.render(pause_text, True, (230, 230, 230))
        surface.blit(txt, txt.get_rect(center=self.pause_btn.center))
        
        pygame.draw.rect(surface, (80, 80, 80), self.reset_btn, border_radius=6)
        txt = self.font.render("Reset", True, (230, 230, 230))
        surface.blit(txt, txt.get_rect(center=self.reset_btn.center))
        
        pygame.draw.rect(surface, (120, 50, 50), self.exit_btn, border_radius=6)
        txt = self.font.render("Exit to Menu", True, (230, 230, 230))
        surface.blit(txt, txt.get_rect(center=self.exit_btn.center))
    
    def get_params(self):
        return {s.label: s.value for s in self.sliders}
    
    def is_paused(self):
        return self.paused
    
    def should_exit(self):
        return self.exit_requested
    
    def reset_exit(self):
        self.exit_requested = False