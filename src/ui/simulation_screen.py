import pygame

from config import (
    MAX_STEPS_PER_FRAME,
    P_GROW,
    P_LIGHTNING,
    P_SPREAD,
    SIM_SPEED,
)
from rendering.camera import Camera
from rendering.renderer import draw_forest
from simulation.grid import Grid
from simulation.rules import Simulation
from ui.panel import UIPanel
from ui.theme import CHAR, PARCHMENT, px, text


class SimulationScreen:
    def __init__(self, width, height, tile_budget, tree_density):
        params = {
            "p_grow": P_GROW,
            "p_lightning": P_LIGHTNING,
            "p_spread": P_SPREAD,
            "sim_speed": SIM_SPEED,
        }
        cols = round((tile_budget * width / height) ** 0.5)
        self.grid = Grid(cols, round(tile_budget / cols), tree_density)
        self.simulation = Simulation(self.grid, params)
        self.panel = UIPanel(params)
        self.camera = Camera(self.grid)
        self.dragging_map = False
        self.pending_steps = 0.0
        self.resize(width, height)

    def resize(self, width, height):
        self.view = pygame.Rect(0, 0, width, height)
        self.panel.resize(width, height)
        self.camera.resize(self.view, self.panel.top_cover, self.panel.bottom_cover)

    def handle_event(self, event):
        was_hidden = self.panel.hidden
        self.panel.handle_event(event)
        if self.panel.hidden != was_hidden:
            self.camera.set_cover(self.panel.top_cover, self.panel.bottom_cover)
            return

        if event.type == pygame.MOUSEWHEEL:
            self.camera.zoom_by(event.y, pygame.mouse.get_pos())
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                self.camera.zoom_by(1, self.view.center)
            elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                self.camera.zoom_by(-1, self.view.center)
            elif event.key in (pygame.K_0, pygame.K_KP_0):
                self.camera.reset()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if not self.panel.hidden and self.panel.buttons["zoom_in"].collidepoint(event.pos):
                self.camera.zoom_by(1, self.view.center)
            elif not self.panel.hidden and self.panel.buttons["zoom_out"].collidepoint(event.pos):
                self.camera.zoom_by(-1, self.view.center)
            else:
                self.dragging_map = not self.panel.covers(event.pos)
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging_map = False
        elif event.type == pygame.MOUSEMOTION and self.dragging_map:
            self.camera.move(*event.rel)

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
        draw_forest(surface, self.grid, self.camera.size, self.camera.left, self.camera.top)
        if self.panel.paused:
            badge = pygame.Rect(0, 0, px(130), px(44))
            badge.midtop = (self.view.centerx, self.panel.top_cover + px(12))
            pygame.draw.rect(surface, CHAR, badge, border_radius=px(22))
            text(surface, "Paused", 24, PARCHMENT, "Bold", center=badge.center)
        self.panel.draw(surface, self.grid)
