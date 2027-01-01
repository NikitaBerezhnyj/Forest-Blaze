import pygame

from ui.theme import CHAR, INK, INK_SOFT, PARCHMENT, PINE, TRACK, font, px, text

HIT_HEIGHT = 32
KNOB_RADIUS = 11


class Slider:
    def __init__(self, key, label, min_val, max_val, value, hint, format_value):
        self.rect = pygame.Rect(0, 0, 0, px(8))
        self.key = key
        self.label = label
        self.min = min_val
        self.max = max_val
        self.value = value
        self.hint = hint
        self.format_value = format_value
        self.dragging = False
        self.hovered = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self._hit_rect().collidepoint(event.pos):
                self.dragging = True
                self._move_to(event.pos[0])
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION:
            self.hovered = self._hit_rect().collidepoint(event.pos)
            if self.dragging:
                self._move_to(event.pos[0])

    def _move_to(self, x):
        ratio = (max(self.rect.left, min(x, self.rect.right)) - self.rect.left) / self.rect.width
        self.value = self.min + ratio * (self.max - self.min)

    def _hit_rect(self):
        return self.rect.inflate(px(KNOB_RADIUS) * 2, px(HIT_HEIGHT) - self.rect.height)

    def draw(self, surface):
        baseline = self.rect.y - px(16)
        text(surface, self.label, 22, INK, "Bold", bottomleft=(self.rect.x, baseline))
        text(surface, self.format_value(self.value), 22, INK_SOFT, bottomright=(self.rect.right, baseline))

        x = self.rect.x + round((self.value - self.min) / (self.max - self.min) * self.rect.width)
        pygame.draw.rect(surface, TRACK, self.rect, border_radius=px(4))
        pygame.draw.rect(
            surface, PINE, (self.rect.x, self.rect.y, x - self.rect.x, self.rect.height), border_radius=px(4)
        )
        radius = px(KNOB_RADIUS + 2 if self.hovered or self.dragging else KNOB_RADIUS)
        pygame.draw.circle(surface, PINE, (x, self.rect.centery), radius)
        pygame.draw.circle(surface, PARCHMENT, (x, self.rect.centery), radius - px(5))

    def draw_hint(self, surface, bottom):
        image = font(20).render(self.hint, True, PARCHMENT)
        box = image.get_rect().inflate(px(24), px(14))
        box.midbottom = (self.rect.centerx, bottom)
        box.clamp_ip(surface.get_rect())
        pygame.draw.rect(surface, CHAR, box, border_radius=px(8))
        surface.blit(image, image.get_rect(center=box.center))
