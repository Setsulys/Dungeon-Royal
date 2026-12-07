from typing import Union

import pygame

from managers import TextMainButton, TextLanguage
from managers.audio_manager import Volume


def menu_handler(buttons_position:list[tuple[pygame.Rect,Union[TextMainButton,Volume,TextLanguage]]],event:pygame.event.Event):
    if event.type == pygame.MOUSEBUTTONUP:
        for rect,button_name in buttons_position:
            if rect.collidepoint(event.pos):
                return button_name
    return None