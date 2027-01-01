import pygame

from rendering.camera import fit
from rendering.renderer import draw_forest
from rendering.sprites import sprites
from simulation.grid import Grid
from simulation.rules import Simulation
from ui.theme import FLAME, INK, INK_SOFT, PARCHMENT, PARCHMENT_DARK, PINE, button, font, text

SIZES = (("Small", 1000), ("Medium", 2500), ("Large", 5000), ("Huge", 10000))
DENSITIES = (0, 0.3, 0.5, 0.7)

BACKDROP_TILE = 32
BACKDROP_PARAMS = {"p_grow": 0.02, "p_lightning": 0.25, "p_spread": 0.2}
BACKDROP_STEP_SECONDS = 0.18

CARD_WIDTH = 760
TITLE_HEIGHT = 216
SETUP_HEIGHT = 224
MAX_CARD_GAP = 220
PADDING = 24
BUTTON_GAP = 8


class WelcomeScreen:
    def __init__(self, width, height):
        self.selected_size = 1
        self.selected_density = 2
        self.resize(width, height)

    def resize(self, width, height):
        self.window = pygame.Rect(0, 0, width, height)
        self.backdrop = Grid(width // BACKDROP_TILE + 1, height // BACKDROP_TILE + 1, 0.55)
        self.simulation = Simulation(self.backdrop, BACKDROP_PARAMS)
        for _ in range(12):
            self.simulation.step()
        self.pending_seconds = 0.0

        gap = min(MAX_CARD_GAP, height - TITLE_HEIGHT - SETUP_HEIGHT - PADDING * 4)
        top = (height - TITLE_HEIGHT - gap - SETUP_HEIGHT) // 2
        self.title_card = pygame.Rect((width - CARD_WIDTH) // 2, top, CARD_WIDTH, TITLE_HEIGHT)
        self.setup_card = pygame.Rect(self.title_card.x, self.title_card.bottom + gap, CARD_WIDTH, SETUP_HEIGHT)

        group_width = (CARD_WIDTH - PADDING * 3) // 2
        option_width = (group_width - BUTTON_GAP * 3) // 4
        options_y = self.setup_card.y + 56

        def row(left):
            return [pygame.Rect(left + i * (option_width + BUTTON_GAP), options_y, option_width, 60) for i in range(4)]

        self.size_btns = row(self.setup_card.x + PADDING)
        self.density_btns = row(self.setup_card.x + PADDING * 2 + group_width)
        self.start_btn = pygame.Rect(
            self.setup_card.x + PADDING, options_y + 84, CARD_WIDTH - PADDING * 2, 60
        )

    def update(self, seconds):
        self.pending_seconds += seconds
        if self.pending_seconds >= BACKDROP_STEP_SECONDS:
            self.pending_seconds = 0.0
            self.simulation.step()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            return True

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, btn in enumerate(self.size_btns):
                if btn.collidepoint(event.pos):
                    self.selected_size = i
            for i, btn in enumerate(self.density_btns):
                if btn.collidepoint(event.pos):
                    self.selected_density = i
            return self.start_btn.collidepoint(event.pos)

        return False

    def draw(self, surface):
        draw_forest(surface, self.backdrop, *fit(self.backdrop, self.window))
        self._draw_title(surface)
        self._draw_setup(surface)

    def _draw_title(self, surface):
        card = self.title_card
        pygame.draw.rect(surface, PARCHMENT, card, border_radius=20)
        text(surface, "Forest Blaze", 72, INK, "ExtraBold", midtop=(card.centerx, card.y + 24))
        text(surface, "Trees grow, lightning strikes, fire spreads. The forest keeps itself in balance.",
             22, INK_SOFT, midtop=(card.centerx, card.y + 120))

        art = sprites(36)
        legend = ((art["tree"][1], "Tree"), (art["fire"][0], "Fire"), (art["burnt"], "Burnt tree"))
        widths = [46 + font(22, "Bold").size(label)[0] for _, label in legend]
        x = card.centerx - (sum(widths) + 56 * (len(legend) - 1)) // 2
        for (image, label), width in zip(legend, widths):
            surface.blit(image, image.get_rect(midleft=(x, card.y + 180)))
            text(surface, label, 22, INK, "Bold", midleft=(x + 46, card.y + 180))
            x += width + 56

    def _draw_setup(self, surface):
        pygame.draw.rect(surface, PARCHMENT, self.setup_card, border_radius=20)

        for heading, buttons in (("Forest size", self.size_btns), ("Trees at the start", self.density_btns)):
            text(surface, heading, 22, INK, "Bold", bottomleft=(buttons[0].x, buttons[0].y - 8))

        for i, ((name, tiles), btn) in enumerate(zip(SIZES, self.size_btns)):
            fill, color = self._colors(i == self.selected_size)
            button(surface, btn, "", fill=fill)
            text(surface, name, 22, color, "Bold", midtop=(btn.centerx, btn.y + 8))
            text(surface, f"{tiles:,}", 18, color, midtop=(btn.centerx, btn.y + 34))

        for i, (density, btn) in enumerate(zip(DENSITIES, self.density_btns)):
            fill, color = self._colors(i == self.selected_density)
            button(surface, btn, f"{density:.0%}", fill=fill, color=color)

        button(surface, self.start_btn, "Start forest", fill=FLAME, size=30)

    def _colors(self, selected):
        return (PINE, PARCHMENT) if selected else (PARCHMENT_DARK, INK)

    def get_settings(self):
        return {"tile_budget": SIZES[self.selected_size][1], "tree_density": DENSITIES[self.selected_density]}
