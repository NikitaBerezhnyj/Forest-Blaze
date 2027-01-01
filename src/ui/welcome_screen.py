import pygame
from config import (
    ACCENT_BORDER,
    ACCENT_HOVER,
    BG_BUTTON,
    BG_DARKEST,
    BORDER_MEDIUM,
    BUTTON_HEIGHT,
    BUTTON_WIDTH_STANDARD,
    COLOR_ACCENT,
    FONT_SIZE_BODY,
    FONT_SIZE_H1,
    FONT_SIZE_H2,
    FONT_SIZE_SMALL,
    RADIUS_LG,
    RADIUS_MD,
    SPACE_LG,
    SPACE_MD,
    SPACE_XL,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)

class WelcomeScreen:
    def __init__(self, screen_width, screen_height):
        self.grid_options = [50, 100, 150, 200]
        self.selected_grid = 1
        
        self.density_options = [0, 0.3, 0.5, 0.7]
        self.selected_density = 0
        
        self.resize(screen_width, screen_height)
    
    def resize(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        self.font_title = pygame.font.SysFont(None, max(FONT_SIZE_H1, min(FONT_SIZE_H1 + 12, screen_height // 10)))
        self.font_subtitle = pygame.font.SysFont(None, max(FONT_SIZE_H2, min(FONT_SIZE_H2 + 4, screen_height // 22)))
        self.font_text = pygame.font.SysFont(None, max(FONT_SIZE_SMALL, min(FONT_SIZE_BODY, screen_height // 30)))
        
        self._create_layout()
        
    def _create_layout(self):
        content_width = min(600, self.screen_width - SPACE_LG)
        
        btn_width = min(BUTTON_WIDTH_STANDARD, content_width)
        btn_height = max(BUTTON_HEIGHT, min(BUTTON_HEIGHT + 20, self.screen_height // 12))
        
        title_y = max(SPACE_XL, self.screen_height * 0.15)
        subtitle_y = title_y + SPACE_XL
        
        grid_section_y = max(subtitle_y + SPACE_XL, self.screen_height * 0.4)
        density_section_y = grid_section_y + 4 * SPACE_MD
        start_btn_y = max(density_section_y + 4 * SPACE_MD, self.screen_height * 0.75)
        
        self.start_btn = pygame.Rect(
            self.screen_width // 2 - btn_width // 2,
            start_btn_y,
            btn_width,
            btn_height
        )
        
        self.grid_btns = []
        btn_size = min(100, (content_width - 3 * SPACE_MD) // 4)
        spacing = min(SPACE_MD, (content_width - btn_size * 4) // 3)
        start_x = self.screen_width // 2 - (btn_size * 4 + spacing * 3) // 2
        
        for i in range(len(self.grid_options)):
            btn = pygame.Rect(
                start_x + i * (btn_size + spacing),
                grid_section_y,
                btn_size,
                max(BUTTON_HEIGHT - 5, min(BUTTON_HEIGHT, self.screen_height // 18))
            )
            self.grid_btns.append(btn)
        
        self.density_btns = []
        for i in range(len(self.density_options)):
            btn = pygame.Rect(
                start_x + i * (btn_size + spacing),
                density_section_y,
                btn_size,
                max(BUTTON_HEIGHT - 5, min(BUTTON_HEIGHT, self.screen_height // 18))
            )
            self.density_btns.append(btn)
        
        self.grid_label_pos = (start_x, grid_section_y - SPACE_MD)
        self.density_label_pos = (start_x, density_section_y - SPACE_MD)
        self.title_y = title_y
        self.subtitle_y = subtitle_y
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.start_btn.collidepoint(event.pos):
                return True
            
            for i, btn in enumerate(self.grid_btns):
                if btn.collidepoint(event.pos):
                    self.selected_grid = i
            
            for i, btn in enumerate(self.density_btns):
                if btn.collidepoint(event.pos):
                    self.selected_density = i
        
        return False
    
    def draw(self, surface):
        surface.fill(BG_DARKEST)
        
        title = self.font_title.render("Forest Blaze", True, TEXT_PRIMARY)
        title_rect = title.get_rect(center=(self.screen_width // 2, self.title_y))
        surface.blit(title, title_rect)
        
        subtitle = self.font_subtitle.render("A Self-Regulating Ecosystem Model", True, TEXT_SECONDARY)
        subtitle_rect = subtitle.get_rect(center=(self.screen_width // 2, self.subtitle_y))
        surface.blit(subtitle, subtitle_rect)
        
        label1 = self.font_text.render("Grid Size:", True, TEXT_SECONDARY)
        surface.blit(label1, self.grid_label_pos)
        
        label2 = self.font_text.render("Initial Tree Density:", True, TEXT_SECONDARY)
        surface.blit(label2, self.density_label_pos)
        
        for i, (btn, size) in enumerate(zip(self.grid_btns, self.grid_options)):
            color = COLOR_ACCENT if i == self.selected_grid else BG_BUTTON
            pygame.draw.rect(surface, color, btn, border_radius=RADIUS_MD)
            pygame.draw.rect(surface, ACCENT_BORDER, btn, BORDER_MEDIUM, border_radius=RADIUS_MD)
            
            text = self.font_text.render(f"{size}x{size}", True, TEXT_PRIMARY)
            text_rect = text.get_rect(center=btn.center)
            surface.blit(text, text_rect)
        
        for i, (btn, dens) in enumerate(zip(self.density_btns, self.density_options)):
            color = COLOR_ACCENT if i == self.selected_density else BG_BUTTON
            pygame.draw.rect(surface, color, btn, border_radius=RADIUS_MD)
            pygame.draw.rect(surface, ACCENT_BORDER, btn, BORDER_MEDIUM, border_radius=RADIUS_MD)
            
            text = self.font_text.render(f"{int(dens*100)}%", True, TEXT_PRIMARY)
            text_rect = text.get_rect(center=btn.center)
            surface.blit(text, text_rect)
        
        pygame.draw.rect(surface, COLOR_ACCENT, self.start_btn, border_radius=RADIUS_LG)
        pygame.draw.rect(surface, ACCENT_HOVER, self.start_btn, BORDER_MEDIUM, border_radius=RADIUS_LG)
        
        start_text = self.font_subtitle.render("Start Simulation", True, TEXT_PRIMARY)
        start_rect = start_text.get_rect(center=self.start_btn.center)
        surface.blit(start_text, start_rect)
    
    def get_settings(self):
        return {
            "grid_size": self.grid_options[self.selected_grid],
            "tree_density": self.density_options[self.selected_density]
        }
