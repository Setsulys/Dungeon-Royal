from abc import ABC
from time import sleep

import pygame.font
from pygame.event import Event

from config import FONT_TYPE, FONT_SIZE
from managers import TextMainButton,SAVES
from screens import Screen, Screen_names
from screens.handler import menu_handler
from tools import create_centered_chained_buttons
from tools.draws import draw_buttons, draw_black_screen


class LoadScreen(Screen, ABC):
    def __init__(self,game):
        self.game = game
        self.police = pygame.font.SysFont(
            FONT_TYPE, FONT_SIZE
        )

        buttons=[
            TextMainButton.SLOT1,
            TextMainButton.SLOT2,
            TextMainButton.SLOT3,
            TextMainButton.RETURN
        ]

        self.buttons = create_centered_chained_buttons(
            game.screen,
            game.window_size.width,
            buttons
        )


    def handle_events(self, events:list[Event]):
        for event in events:
            button = menu_handler(self.buttons,event)
            if button == TextMainButton.RETURN:
                self.game.change_screen(Screen_names.MAIN_MENU)
                return
            match button:
                case TextMainButton.SLOT1:
                    print("slot 1")
                    #SAVES.load_game(self.game,1)
                case TextMainButton.SLOT2:
                    print("slot 1")
                    #SAVES.load_game(self.game,2)
                case TextMainButton.SLOT3:
                    print("slot 1")
                    #SAVES.load_game(self.game,3)
                case _:
                    continue

            self.game.change_screen(Screen_names.GAME)
            return

    def update(self,dt):
        pass

    def draw(self,screen):
        draw_black_screen(screen)
        draw_buttons(screen,self.buttons,self.police)



