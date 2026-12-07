import pygame

from config import FONT_SIZE, FONT_TYPE, CONTEXT
from managers.audio_manager import Volume
from screens.handler import menu_handler
from screens.screen import Screen
from tools import create_centered_chained_buttons
from tools.draws import Orientation, draw_black_screen


class SettingsScreen(Screen):
    def __init__(self, game):
        self.game = game
        self.police = pygame.font.SysFont(
            FONT_TYPE,FONT_SIZE
        )

        buttons = [
            Volume.UP,
            Volume.DOWN,
            CONTEXT.current_language,
        ]

        self.buttons = create_centered_chained_buttons(
            screen= game.screen,
            window_width= game.window_size.width,
            orientation = Orientation.VERTICAL,
            buttons = buttons,
            width_modifier= 3,
            height_modifier= 6
        )

    def handle_events(self, events):
        for event in events:
            button = menu_handler(self.buttons,event)


            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    self.game.change_screen("menu")
                    return

    def update(self, dt):
        pass

    def draw(self, screen):
        draw_black_screen(screen)
        screen.fill((40, 40, 80))