import pygame

from managers import TextMainButton


def menu_handler(buttons_position:list[tuple[pygame.Rect,TextMainButton]],event:pygame.event.Event):
    if event.type == pygame.MOUSEBUTTONUP:
        for rect,button_name in buttons_position:
            if rect.collidepoint(event.pos):
                return button_name
    return None