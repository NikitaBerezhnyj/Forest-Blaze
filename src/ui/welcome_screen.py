import pygame

from rendering.camera import fit
from rendering.renderer import draw_forest
from rendering.sprites import sprites
from simulation.grid import Grid
from ui.theme import FLAME, INK, INK_SOFT, PARCHMENT, PINE, app_icon, button, font, text

SIZES = (("Small", 1000), ("Medium", 2500), ("Large", 5000), ("Huge", 10000))
DENSITIES = (0, 0.3, 0.5, 0.7)
BACKDROP_TILE = 32


class WelcomeScreen:
    def __init__(self, width, height):
        self.selected_size = 1
        self.selected_density = 2
        self.resize(width, height)

    def resize(self, width, height):
        self.window = pygame.Rect(0, 0, width, height)
        self.backdrop = Grid(width // BACKDROP_TILE + 1, height // BACKDROP_TILE + 1, 0.45)
        self.card = pygame.Rect(0, 0, 640, 600)
        self.card.center = self.window.center

        left, width = self.card.x + 48, self.card.width - 96
        option = (width - 36) // 4
        self.size_btns = [pygame.Rect(left + i * (option + 12), self.card.y + 280, option, 60) for i in range(4)]
        self.density_btns = [pygame.Rect(left + i * (option + 12), self.card.y + 396, option, 48) for i in range(4)]
        self.start_btn = pygame.Rect(left, self.card.y + 492, width, 64)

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
        pygame.draw.rect(surface, PARCHMENT, self.card, border_radius=20)

        center, top, left = self.card.centerx, self.card.y, self.card.x + 48
        title_x = center - (88 + font(64, "ExtraBold").size("Forest Blaze")[0]) // 2
        surface.blit(app_icon(72, 16), (title_x, top + 30))
        text(surface, "Forest Blaze", 64, INK, "ExtraBold", topleft=(title_x + 88, top + 28))
        text(surface, "Trees grow, lightning strikes, fire spreads.", 24, INK_SOFT, midtop=(center, top + 108))
        text(surface, "Watch the forest keep itself in balance.", 24, INK_SOFT, midtop=(center, top + 138))

        art = sprites(36)
        legend = ((art["tree"][1], "Tree"), (art["fire"][0], "Fire"), (art["stump"], "Burnt stump"))
        legend_width = sum(46 + font(24, "Bold").size(label)[0] for _, label in legend) + 56 * (len(legend) - 1)
        x = center - legend_width // 2
        for image, label in legend:
            surface.blit(image, (x, top + 184))
            x = text(surface, label, 24, INK, "Bold", midleft=(x + 46, top + 202)).right + 56

        text(surface, "Forest size", 24, INK, "Bold", bottomleft=(left, top + 272))
        for i, ((name, tiles), btn) in enumerate(zip(SIZES, self.size_btns)):
            fill, color = self._colors(i == self.selected_size)
            button(surface, btn, "", fill=fill)
            text(surface, name, 24, color, "Bold", midtop=(btn.centerx, btn.y + 7))
            text(surface, f"{tiles:,} tiles", 18, color, midtop=(btn.centerx, btn.y + 34))

        text(surface, "Trees at the start", 24, INK, "Bold", bottomleft=(left, top + 388))
        for i, (density, btn) in enumerate(zip(DENSITIES, self.density_btns)):
            fill, color = self._colors(i == self.selected_density)
            button(surface, btn, f"{density:.0%}", fill=fill, color=color)

        button(surface, self.start_btn, "Start forest", fill=FLAME, size=30)

    def _colors(self, selected):
        return (PINE, PARCHMENT) if selected else ((226, 218, 198), INK)

    def get_settings(self):
        return {"tile_budget": SIZES[self.selected_size][1], "tree_density": DENSITIES[self.selected_density]}
