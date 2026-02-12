import pygame
from config import *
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
        
        self.padding = max(SPACE_MD, min(SPACE_LG, width // 16))
        
        self._create_layout(x, width, height, params)
        
        self.paused = False
        self.defaults = params.copy()
        self.exit_requested = False
    
    def _create_layout(self, x, width, height, params):
        padding = self.padding
        content_width = width - padding * 2

        stats_height = max(140, min(160, height // 4))
        stats_y = SPACE_LG
        self.stats = Stats(x + padding, stats_y, content_width, stats_height)

        slider_spacing = max(50, min(80, height // 9))
        self.slider_start_y = stats_y + stats_height + SPACE_LG  # Зберігаємо як атрибут
        self.sliders = [
            Slider(x + padding, self.slider_start_y, content_width, 0.0, 0.1, 
                params["p_grow"], "p_grow", TOOLTIPS["p_grow"]),
            Slider(x + padding, self.slider_start_y + slider_spacing, content_width, 0.0, 0.1, 
                params["p_lightning"], "p_lightning", TOOLTIPS["p_lightning"]),
            Slider(x + padding, self.slider_start_y + slider_spacing * 2, content_width, 0.0, 1.0, 
                params["p_spread"], "p_spread", TOOLTIPS["p_spread"]),
            Slider(x + padding, self.slider_start_y + slider_spacing * 3, content_width, 1, 120, 
                params.get("sim_speed", 60), "sim_speed", TOOLTIPS["sim_speed"]),
        ]
        
        btn_height = BUTTON_HEIGHT
        btn_spacing = SPACE_MD
        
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
       
        title_y = self.rect.y + self.padding
        title = self.font_title.render("Forest Blaze", True, TEXT_PRIMARY)
        surface.blit(title, (self.rect.x + self.padding, title_y))
       
        stats_y = title_y + self.font_title.get_height() + SPACE_SM
        self.stats.rect.y = stats_y 
        self.stats.draw(surface, grid)
        
        slider_font_height = self.font.get_height()
        slider_total_height = SLIDER_TRACK_HEIGHT + SLIDER_HANDLE_RADIUS*2 + slider_font_height + SPACE_SM

        for i, s in enumerate(self.sliders):
            s.rect.y = self.slider_start_y + i * slider_total_height
            label = PARAM_NAMES.get(s.label, s.label)
            s.draw(surface, self.font, label)
        
        pause_color = COLOR_DANGER if self.paused else COLOR_ACCENT
        pygame.draw.rect(surface, pause_color, self.pause_btn, border_radius=RADIUS_MD)
        pause_text = "Resume" if self.paused else "Pause"
        txt = self.font.render(pause_text, True, TEXT_PRIMARY)
        surface.blit(txt, txt.get_rect(center=self.pause_btn.center))
        
        pygame.draw.rect(surface, BG_BUTTON, self.reset_btn, border_radius=RADIUS_MD)
        txt = self.font.render("Reset", True, TEXT_PRIMARY)
        surface.blit(txt, txt.get_rect(center=self.reset_btn.center))
        
        pygame.draw.rect(surface, COLOR_DANGER, self.exit_btn, border_radius=RADIUS_MD)
        txt = self.font.render("Exit to Menu", True, TEXT_PRIMARY)
        surface.blit(txt, txt.get_rect(center=self.exit_btn.center))
    
    def get_params(self):
        return {s.label: s.value for s in self.sliders}
    
    def is_paused(self):
        return self.paused
    
    def should_exit(self):
        return self.exit_requested
    
    def reset_exit(self):
        self.exit_requested = False