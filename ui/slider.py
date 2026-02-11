import pygame

class Slider:
    def __init__(self, x, y, width, min_val, max_val, value, label):
        self.rect = pygame.Rect(x, y, width, 6)
        self.handle_radius = 8
        self.min = min_val
        self.max = max_val
        self.value = value
        self.label = label
        self.dragging = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self._handle_rect().collidepoint(event.pos):
                self.dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION and self.dragging:
            x = max(self.rect.left, min(event.pos[0], self.rect.right))
            ratio = (x - self.rect.left) / self.rect.width
            self.value = self.min + ratio * (self.max - self.min)

    def draw(self, surface, font, label_override=None):
        label_text = label_override if label_override else self.label
        label_surf = font.render(f"{label_text}: {self.value:.4f}", True, (220, 220, 220))
        surface.blit(label_surf, (self.rect.x, self.rect.y - 22))

        pygame.draw.rect(surface, (100, 100, 100), self.rect)
        pygame.draw.circle(surface, (200, 200, 200), self._handle_rect().center, self.handle_radius)

    def _handle_rect(self):
        ratio = (self.value - self.min) / (self.max - self.min)
        x = self.rect.left + ratio * self.rect.width
        return pygame.Rect(x - 8, self.rect.centery - 8, 16, 16)

