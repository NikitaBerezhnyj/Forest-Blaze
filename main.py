import pygame
from config import *
from simulation.grid import Grid
from simulation.rules import Simulation
from rendering.renderer import Renderer
from ui.panel import UIPanel
from ui.welcome_screen import WelcomeScreen

def calculate_panel_width(window_width):
    panel_width = int(window_width * UI_PANEL_RATIO)
    return max(UI_PANEL_MIN_WIDTH, min(UI_PANEL_MAX_WIDTH, panel_width))

def calculate_simulation_layout(sim_area_width, sim_area_height, grid_size, padding=SIM_PADDING):
    available_width = sim_area_width - (padding * 2)
    available_height = sim_area_height - (padding * 2)
    
    max_cell_size_by_width = available_width // grid_size
    max_cell_size_by_height = available_height // grid_size
    
    cell_size = min(max_cell_size_by_width, max_cell_size_by_height)
    
    cell_size = max(1, cell_size)
    
    actual_sim_size = cell_size * grid_size
    
    offset_x = (sim_area_width - actual_sim_size) // 2
    offset_y = (sim_area_height - actual_sim_size) // 2
    
    return cell_size, offset_x, offset_y

def main():
    pygame.init()
    
    screen = pygame.display.set_mode(
        (DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT),
        pygame.RESIZABLE
    )
    pygame.display.set_caption("Forest Blaze")
    clock = pygame.time.Clock()
    
    current_width = DEFAULT_WINDOW_WIDTH
    current_height = DEFAULT_WINDOW_HEIGHT
    
    welcome = WelcomeScreen(current_width, current_height)
    in_welcome = True
    
    grid = None
    sim = None
    ui = None
    renderer = None
    grid_size = None
    
    running = True
    while running:
        if in_welcome:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.VIDEORESIZE:
                    w = max(MIN_WINDOW_WIDTH, event.w)
                    h = max(MIN_WINDOW_HEIGHT, event.h)
                    
                    if w / h > ASPECT_RATIO:
                        w = int(h * ASPECT_RATIO)
                    else:
                        h = int(w / ASPECT_RATIO)
                    
                    current_width = w
                    current_height = h
                    
                    screen = pygame.display.set_mode((current_width, current_height), pygame.RESIZABLE)
                    welcome = WelcomeScreen(current_width, current_height)
                
                elif welcome.handle_event(event):
                    settings = welcome.get_settings()
                    grid_size = settings["grid_size"]
                    
                    panel_width = calculate_panel_width(current_width)
                    sim_width = current_width - panel_width
                    
                    cell_size, offset_x, offset_y = calculate_simulation_layout(
                        sim_width, current_height, grid_size
                    )
                    
                    grid = Grid(grid_size, settings["tree_density"])
                    
                    params = {
                        "p_grow": P_GROW,
                        "p_lightning": P_LIGHTNING,
                        "p_spread": P_SPREAD,
                        "sim_speed": FPS
                    }
                    
                    sim = Simulation(grid, params)
                    ui = UIPanel(sim_width, panel_width, current_height, params)
                    renderer = Renderer(
                        screen,
                        grid,
                        cell_size,
                        {
                            0: COLOR_EMPTY,
                            1: COLOR_TREE,
                            2: COLOR_FIRE
                        },
                        offset_x,
                        offset_y
                    )
                    
                    in_welcome = False
            
            screen.fill(BG_DARKEST)
            welcome.draw(screen)
            pygame.display.flip()
            clock.tick(FPS)
        
        else:
            sim_speed = ui.get_params().get("sim_speed", FPS)
            clock.tick(sim_speed)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.VIDEORESIZE:
                    current_width = max(MIN_WINDOW_WIDTH, event.w)
                    current_height = max(MIN_WINDOW_HEIGHT, event.h)
                    screen = pygame.display.set_mode((current_width, current_height), pygame.RESIZABLE)
                    
                    panel_width = calculate_panel_width(current_width)
                    sim_width = current_width - panel_width
                    
                    cell_size, offset_x, offset_y = calculate_simulation_layout(
                        sim_width, current_height, grid_size
                    )
                    
                    ui = UIPanel(sim_width, panel_width, current_height, ui.get_params())
                    
                    renderer = Renderer(
                        screen,
                        grid,
                        cell_size,
                        {
                            0: COLOR_EMPTY,
                            1: COLOR_TREE,
                            2: COLOR_FIRE
                        },
                        offset_x,
                        offset_y
                    )
                
                else:
                    ui.handle_event(event)
            
            if ui.should_exit():
                welcome = WelcomeScreen(current_width, current_height)
                in_welcome = True
                ui.reset_exit()
                continue
            
            if not ui.is_paused():
                sim.params.update(ui.get_params())
                sim.step()
            
            screen.fill(BG_DARKEST)
            renderer.draw()
            ui.draw(screen, grid)
            
            pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
    main()