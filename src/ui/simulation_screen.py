import pygame

from config import (
    BOTTOM_BAR_HEIGHT,
    MAX_STEPS_PER_FRAME,
    P_GROW,
    P_LIGHTNING,
    P_SPREAD,
    SIM_SPEED,
    TOP_BAR_HEIGHT,
)
from rendering.renderer import draw_forest
from simulation.grid import Grid
from simulation.rules import Simulation
from ui.panel import UIPanel
from ui.theme import CHAR, PARCHMENT, text


def map_area(width, height):
    return pygame.Rect(0, TOP_BAR_HEIGHT, width, height - TOP_BAR_HEIGHT - BOTTOM_BAR_HEIGHT)


class SimulationScreen:
    def __init__(self, width, height, tile_budget, tree_density):
        params = {
            "p_grow": P_GROW,
            "p_lightning": P_LIGHTNING,
            "p_spread": P_SPREAD,
            "sim_speed": SIM_SPEED,
        }
        area = map_area(width, height)
        cols = round((tile_budget * area.width / area.height) ** 0.5)
        self.grid = Grid(cols, round(tile_budget / cols), tree_density)
        self.simulation = Simulation(self.grid, params)
        self.panel = UIPanel(params)
        self.pending_steps = 0.0
        self.resize(width, height)

    def resize(self, width, height):
        self.area = map_area(width, height)
        self.panel.resize(width, height)

    def handle_event(self, event):
        self.panel.handle_event(event)

    def wants_exit(self):
        return self.panel.exit_requested

    def update(self, seconds):
        if self.panel.paused:
            return

        params = self.panel.get_params()
        self.simulation.params.update(params)
        self.pending_steps += seconds * params["sim_speed"]
        steps = int(self.pending_steps)
        self.pending_steps -= steps
        # Dropping the backlog keeps the UI responsive when a large grid cannot keep up.
        for _ in range(min(steps, MAX_STEPS_PER_FRAME)):
            self.simulation.step()

    def draw(self, surface):
        draw_forest(surface, self.grid, self.area)
        if self.panel.paused:
            badge = pygame.Rect(0, 0, 130, 44)
            badge.midtop = (self.area.centerx, self.area.y + 16)
            pygame.draw.rect(surface, CHAR, badge, border_radius=22)
            text(surface, "Paused", 24, PARCHMENT, "Bold", center=badge.center)
        self.panel.draw(surface, self.grid)
