import pygame
from config import *
from simulation.grid import Grid
from simulation.rules import Simulation
from rendering.renderer import Renderer
from ui.panel import UIPanel

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Forest Fire Simulation")

    clock = pygame.time.Clock()

    grid = Grid(GRID_SIZE)

    params = {
        "p_grow": P_GROW,
        "p_lightning": P_LIGHTNING,
        "p_spread": P_SPREAD,
        "sim_speed": FPS
    }

    sim = Simulation(grid, params)
    ui = UIPanel(SIM_WIDTH, UI_PANEL_WIDTH, params)

    renderer = Renderer(
        screen,
        grid,
        CELL_SIZE,
        {
            0: COLOR_EMPTY,
            1: COLOR_TREE,
            2: COLOR_FIRE
        }
    )

    running = True
    while running:
        sim_speed = ui.get_params().get("sim_speed", FPS)
        clock.tick(sim_speed)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            ui.handle_event(event)

        sim.params.update(ui.get_params())
        sim.step()

        screen.fill((0, 0, 0))
        renderer.draw()
        ui.draw(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()