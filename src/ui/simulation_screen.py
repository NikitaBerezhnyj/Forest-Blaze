from config import FPS, P_GROW, P_LIGHTNING, P_SPREAD, UI_PANEL_MAX_WIDTH, UI_PANEL_MIN_WIDTH, UI_PANEL_RATIO
from rendering.renderer import Renderer
from simulation.grid import Grid
from simulation.rules import Simulation
from ui.panel import UIPanel


class SimulationScreen:
    def __init__(self, width, height, grid_size, tree_density):
        params = {
            "p_grow": P_GROW,
            "p_lightning": P_LIGHTNING,
            "p_spread": P_SPREAD,
            "sim_speed": FPS,
        }
        self.grid = Grid(grid_size, tree_density)
        self.simulation = Simulation(self.grid, params)
        self.renderer = Renderer(self.grid)
        self.panel = UIPanel(params)
        self.resize(width, height)

    def resize(self, width, height):
        panel_width = int(width * UI_PANEL_RATIO)
        panel_width = max(UI_PANEL_MIN_WIDTH, min(UI_PANEL_MAX_WIDTH, panel_width))
        self.area_width = width - panel_width
        self.area_height = height
        self.panel.resize(self.area_width, panel_width, height)

    def handle_event(self, event):
        self.panel.handle_event(event)

    def wants_exit(self):
        return self.panel.exit_requested

    def speed(self):
        return self.panel.get_params()["sim_speed"]

    def update(self):
        if not self.panel.paused:
            self.simulation.params.update(self.panel.get_params())
            self.simulation.step()

    def draw(self, surface):
        self.renderer.draw(surface, self.area_width, self.area_height)
        self.panel.draw(surface, self.grid)
