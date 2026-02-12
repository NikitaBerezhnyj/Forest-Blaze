import pygame
from config import *

class WelcomeScreen:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Адаптивні розміри шрифтів
        self.font_title = pygame.font.SysFont(None, max(48, min(72, screen_height // 10)))
        self.font_subtitle = pygame.font.SysFont(None, max(24, min(32, screen_height // 22)))
        self.font_text = pygame.font.SysFont(None, max(18, min(24, screen_height // 30)))
        
        # Опції
        self.grid_options = [50, 100, 150, 200]
        self.selected_grid = 1
        
        self.density_options = [0, 0.3, 0.5, 0.7]
        self.selected_density = 0
        
        self._create_layout()
        
    def _create_layout(self):
        """Створює адаптивний layout для всіх елементів"""
        # Визначаємо доступний простір
        content_width = min(600, self.screen_width - 40)
        
        # Кнопка Start
        btn_width = min(300, content_width)
        btn_height = max(50, min(60, self.screen_height // 12))
        
        # Позиціонування по вертикалі (адаптивно)
        title_y = max(80, self.screen_height * 0.15)
        subtitle_y = title_y + 50
        
        # Секція Grid Size
        grid_section_y = max(subtitle_y + 80, self.screen_height * 0.4)
        
        # Секція Density
        density_section_y = grid_section_y + 120
        
        # Кнопка Start
        start_btn_y = max(density_section_y + 120, self.screen_height * 0.75)
        
        self.start_btn = pygame.Rect(
            self.screen_width // 2 - btn_width // 2,
            start_btn_y,
            btn_width,
            btn_height
        )
        
        # Grid size buttons - адаптивні
        self.grid_btns = []
        btn_size = min(100, (content_width - 30) // 4)
        spacing = min(20, (content_width - btn_size * 4) // 3)
        
        start_x = self.screen_width // 2 - (btn_size * 4 + spacing * 3) // 2
        
        for i in range(len(self.grid_options)):
            btn = pygame.Rect(
                start_x + i * (btn_size + spacing),
                grid_section_y,
                btn_size,
                max(35, min(40, self.screen_height // 18))
            )
            self.grid_btns.append(btn)
        
        # Density buttons - такі ж адаптивні
        self.density_btns = []
        for i in range(len(self.density_options)):
            btn = pygame.Rect(
                start_x + i * (btn_size + spacing),
                density_section_y,
                btn_size,
                max(35, min(40, self.screen_height // 18))
            )
            self.density_btns.append(btn)
        
        # Зберігаємо позиції для лейблів
        self.grid_label_pos = (start_x, grid_section_y - 30)
        self.density_label_pos = (start_x, density_section_y - 30)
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
        surface.fill((15, 15, 25))
        
        # Заголовок
        title = self.font_title.render("Forest Blaze", True, (240, 240, 240))
        title_rect = title.get_rect(center=(self.screen_width // 2, self.title_y))
        surface.blit(title, title_rect)
        
        # Підзаголовок
        subtitle = self.font_subtitle.render("A Self-Regulating Ecosystem Model", True, (180, 180, 180))
        subtitle_rect = subtitle.get_rect(center=(self.screen_width // 2, self.subtitle_y))
        surface.blit(subtitle, subtitle_rect)
        
        # Grid Size Section
        label1 = self.font_text.render("Grid Size:", True, (200, 200, 200))
        surface.blit(label1, self.grid_label_pos)
        
        for i, (btn, size) in enumerate(zip(self.grid_btns, self.grid_options)):
            color = COLOR_ACCENT if i == self.selected_grid else (60, 60, 60)
            pygame.draw.rect(surface, color, btn, border_radius=8)
            pygame.draw.rect(surface, (120, 120, 120), btn, 2, border_radius=8)
            
            text = self.font_text.render(f"{size}x{size}", True, (240, 240, 240))
            text_rect = text.get_rect(center=btn.center)
            surface.blit(text, text_rect)
        
        # Tree Density Section
        label2 = self.font_text.render("Initial Tree Density:", True, (200, 200, 200))
        surface.blit(label2, self.density_label_pos)
        
        for i, (btn, dens) in enumerate(zip(self.density_btns, self.density_options)):
            color = COLOR_ACCENT if i == self.selected_density else (60, 60, 60)
            pygame.draw.rect(surface, color, btn, border_radius=8)
            pygame.draw.rect(surface, (120, 120, 120), btn, 2, border_radius=8)
            
            text = self.font_text.render(f"{int(dens*100)}%", True, (240, 240, 240))
            text_rect = text.get_rect(center=btn.center)
            surface.blit(text, text_rect)
        
        # Start кнопка
        pygame.draw.rect(surface, COLOR_ACCENT, self.start_btn, border_radius=12)
        pygame.draw.rect(surface, (100, 160, 200), self.start_btn, 3, border_radius=12)
        
        start_text = self.font_subtitle.render("Start Simulation", True, (255, 255, 255))
        start_rect = start_text.get_rect(center=self.start_btn.center)
        surface.blit(start_text, start_rect)
    
    def get_settings(self):
        return {
            "grid_size": self.grid_options[self.selected_grid],
            "tree_density": self.density_options[self.selected_density]
        }