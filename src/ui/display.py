import sys

import pygame

from config import MIN_WINDOW_HEIGHT, MIN_WINDOW_WIDTH

TASKBAR_ALLOWANCE = 80


def opt_out_of_os_scaling():
    # Otherwise Windows bitmap-stretches the window on scaled screens and everything looks blurry.
    if sys.platform == "win32":
        import ctypes

        ctypes.windll.user32.SetProcessDPIAware()


def scale_factor():
    if sys.platform != "win32":
        return 1.0

    import ctypes

    wanted = ctypes.windll.user32.GetDpiForSystem() / 96
    width, height = pygame.display.get_desktop_sizes()[0]
    fits = min(width / MIN_WINDOW_WIDTH, (height - TASKBAR_ALLOWANCE) / MIN_WINDOW_HEIGHT)
    return max(1.0, min(wanted, fits))
