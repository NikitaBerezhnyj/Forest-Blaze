import pygame
from config import (
    ACCENT_BORDER,
    ACCENT_HOVER,
    ACCENT_PRIMARY,
    BG_BUTTON,
    BORDER_THIN,
    RADIUS_SM,
    SLIDER_HANDLE_RADIUS,
    SLIDER_TRACK_HEIGHT,
    SPACE_SM,
    SPACE_XS,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    TOOLTIP_PADDING,
)

class Slider:
    def __init__(self, key, label, min_val, max_val, value, tooltip):
        self.rect = pygame.Rect(0, 0, 0, SLIDER_TRACK_HEIGHT)
        self.handle_radius = SLIDER_HANDLE_RADIUS
        self.min = min_val
        self.max = max_val
        self.value = value
        self.key = key
        self.label = label
        self.tooltip = tooltip
        self.dragging = False
        self.hovered = False
        
        self.tooltip_font = pygame.font.SysFont(None, 18)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self._handle_rect().collidepoint(event.pos):
                self.dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION:
            handle_rect = self._handle_rect()
            self.hovered = handle_rect.collidepoint(event.pos)
            
            if self.dragging:
                x = max(self.rect.left, min(event.pos[0], self.rect.right))
                ratio = (x - self.rect.left) / self.rect.width
                self.value = self.min + ratio * (self.max - self.min)
    
    def draw(self, surface, font):
        label_surf = font.render(f"{self.label}: {self.value:.4f}", True, TEXT_SECONDARY)
        surface.blit(label_surf, (self.rect.x, self.rect.y - SLIDER_TRACK_HEIGHT - SPACE_SM))
        
        pygame.draw.rect(surface, BG_BUTTON, self.rect, border_radius=RADIUS_SM)
        
        handle_color = ACCENT_HOVER if self.hovered else ACCENT_PRIMARY
        pygame.draw.circle(surface, handle_color, self._handle_rect().center, self.handle_radius)
        pygame.draw.circle(surface, ACCENT_BORDER, self._handle_rect().center, self.handle_radius, BORDER_THIN)
    
    def draw_tooltip(self, surface):
        tooltip_surf = self.tooltip_font.render(self.tooltip, True, TEXT_PRIMARY)
        padding = TOOLTIP_PADDING
        tooltip_width = tooltip_surf.get_width() + padding * 2
        tooltip_height = tooltip_surf.get_height() + padding * 2
        
        tooltip_x = self.rect.centerx - tooltip_width // 2
        tooltip_y = self.rect.y + tooltip_height + SPACE_XS
        
        tooltip_rect = pygame.Rect(tooltip_x, tooltip_y, tooltip_width, tooltip_height)
        
        pygame.draw.rect(surface, BG_BUTTON, tooltip_rect, border_radius=RADIUS_SM)
        pygame.draw.rect(surface, ACCENT_BORDER, tooltip_rect, BORDER_THIN, border_radius=RADIUS_SM)
        
        text_pos = (tooltip_x + padding, tooltip_y + padding)
        surface.blit(tooltip_surf, text_pos)
    
    def _handle_rect(self):
        ratio = (self.value - self.min) / (self.max - self.min)
        x = self.rect.left + ratio * self.rect.width
        return pygame.Rect(x - self.handle_radius, self.rect.centery - self.handle_radius,
                           self.handle_radius * 2, self.handle_radius * 2)