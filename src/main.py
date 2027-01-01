import pygame

from config import (
    BG_DARKEST,
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    FPS,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
)
from ui.simulation_screen import SimulationScreen
from ui.welcome_screen import WelcomeScreen


def main():
    pygame.init()

    window = pygame.display.set_mode((DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption("Forest Blaze")
    clock = pygame.time.Clock()

    welcome = WelcomeScreen(*window.get_size())
    simulation = None

    running = True
    while running:
        clock.tick(simulation.speed() if simulation else FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.VIDEORESIZE:
                size = (max(MIN_WINDOW_WIDTH, event.w), max(MIN_WINDOW_HEIGHT, event.h))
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

        window.fill(BG_DARKEST)
        if simulation:
            simulation.update()
            simulation.draw(window)
        else:
            welcome.draw(window)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
