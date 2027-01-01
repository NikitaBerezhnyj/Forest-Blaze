import sys

import pygame

from config import (
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    FPS,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
)
from ui.display import opt_out_of_os_scaling, scale_factor
from ui.simulation_screen import SimulationScreen
from ui.theme import app_icon, px, set_scale
from ui.welcome_screen import WelcomeScreen


def main():
    # Without its own AppUserModelID, Windows shows the Python icon in the taskbar.
    if sys.platform == "win32":
        import ctypes

        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("NikitaBerezhnyj.ForestBlaze")

    opt_out_of_os_scaling()
    pygame.init()
    set_scale(scale_factor())
    pygame.display.set_icon(app_icon(256))

    window = pygame.display.set_mode((px(DEFAULT_WINDOW_WIDTH), px(DEFAULT_WINDOW_HEIGHT)), pygame.RESIZABLE)
    pygame.display.set_caption("Forest Blaze")
    clock = pygame.time.Clock()

    welcome = WelcomeScreen(*window.get_size())
    simulation = None

    running = True
    while running:
        seconds = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.VIDEORESIZE:
                size = (max(px(MIN_WINDOW_WIDTH), event.w), max(px(MIN_WINDOW_HEIGHT), event.h))
                window = pygame.display.set_mode(size, pygame.RESIZABLE)
                welcome.resize(*size)
                if simulation:
                    simulation.resize(*size)

            elif simulation:
                simulation.handle_event(event)

            elif welcome.handle_event(event):
                simulation = SimulationScreen(*window.get_size(), **welcome.get_settings())

        if simulation and simulation.wants_exit():
            simulation = None

        if simulation:
            simulation.update(seconds)
            simulation.draw(window)
        else:
            welcome.update(seconds)
            welcome.draw(window)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
