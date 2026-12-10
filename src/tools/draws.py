import pygame
from pygame.surface import SurfaceType
from enum import Enum,auto

from managers import TextMainButton
from config import CONTEXT

class Orientation(Enum):
    VERTICAL = auto()
    HORIZONTAL = auto()

# def create_setting_buttons(
#         screen: SurfaceType,
#
# ):


def create_centered_chained_buttons(
        screen:SurfaceType,
        orientation:Orientation,
        buttons,
        width_modifier:float=1.0,
        height_modifier:float=1.0
):

    width = CONTEXT.windows.width
    height = CONTEXT.windows.height


    button_width,button_height = width /10, height / 10
    button_width_m,button_height_m = button_width*width_modifier, button_height*height_modifier
    spacing = width/100 + width_modifier
    screen_rect = screen.get_rect()
    vertical_offset = (button_height - height / 10) //2

    button_nb = len(buttons) - 1
    list_rects = []

    match orientation:
        case Orientation.VERTICAL:
            total_bloc_size = (button_nb * button_height_m) + ((button_nb - 1)*spacing)
            start=(height - total_bloc_size)//2

            for i in range(button_nb):
                position = start + i * (button_height_m + spacing)
                rect = pygame.Rect(0,position,button_width_m,button_height_m)
                rect.centerx = screen_rect.centerx
                list_rects.append(rect)

        case Orientation.HORIZONTAL:
            total_bloc_size = (button_nb * button_width_m) + ((button_nb - 1)*spacing)
            start = (width - total_bloc_size)//2

            for i in range(button_nb):
                position = start + i * (button_width_m + spacing)
                rect = pygame.Rect(position,0,button_width_m,button_height_m)
                rect.centery = screen_rect.centery -vertical_offset
                list_rects.append(rect)
        case _:
            raise Exception("Invalid orientation value")

    return_rect = pygame.Rect(0,0,button_width,button_height)
    return_rect.centerx = screen_rect.centerx
    return_rect.bottom = screen_rect.bottom - spacing*2

    list_rects.append(return_rect)

    return list(zip(list_rects,buttons))


def toggle_button():

    CONTEXT.current_language


def draw_buttons(screen:SurfaceType, list_rec_buttons:list[tuple[pygame.Rect,TextMainButton]], police:pygame.font.Font):
    for rect,text in list_rec_buttons:
        text_surface = police.render(CONTEXT.read(text), True, (255, 255, 255))
        text_rect = text_surface.get_rect()
        text_rect.center = rect.center
        pygame.draw.rect(screen,(0,128,255),rect,border_radius=5)
        screen.blit(text_surface, text_rect)

def draw_black_screen(screen):
    screen.fill((0,0,0))
