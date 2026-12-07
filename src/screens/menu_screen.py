import pygame
from pygame.event import Event

from managers import read_image, ImageManager,TextMainButton
from screens import Screen
from screens.handler import menu_handler
from tools import create_centered_chained_buttons

from config import FONT_SIZE,FONT_TYPE

from screens import Screen_names
from tools.draws import draw_buttons, draw_black_screen, Orientation


class MenuScreen(Screen):
    def __init__(self,game):
        self.game = game
        self.police = pygame.font.SysFont(
            FONT_TYPE,
            FONT_SIZE
        )

        buttons = [
            TextMainButton.NEW_GAME,
            TextMainButton.LOAD,
            TextMainButton.SETTING,
            TextMainButton.LEAVE
        ]

        self.buttons = create_centered_chained_buttons(
            screen=game.screen,
            window_width= game.window_size.width,
            orientation = Orientation.VERTICAL,
            buttons =buttons,
            width_modifier= 4,
            height_modifier= 1.5,
        )

    def handle_events(self,events:list[Event]):
        for event in events:
            button = menu_handler(self.buttons,event)

            if button == TextMainButton.NEW_GAME:
                self.game.change_screen(Screen_names.GAME)
                return
            elif button == TextMainButton.LOAD:
                self.game.change_screen(Screen_names.LOAD)
                return
            elif button == TextMainButton.SETTING:
                self.game.change_screen(Screen_names.SETTING)
                return
            elif button == TextMainButton.LEAVE:
                self.game.running = False
                return

    def update(self,dt):
        pass

    def draw(self,screen):
        draw_black_screen(screen)
        read_image(screen, ImageManager.Player,(0,0))
        draw_buttons(screen,self.buttons,self.police)



