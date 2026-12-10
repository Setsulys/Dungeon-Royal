import pygame

from config.game_context import GameContext
from managers import TextKey
from managers import game_icon

CONTEXT = GameContext()

def icon_and_title():
    pygame.display.set_caption(CONTEXT.read(TextKey.GAME_TITLE))
    game_icon()

__all__=["GameContext",
         "CONTEXT",
         "icon_and_title"]
