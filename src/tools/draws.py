import pygame
from pygame.surface import SurfaceType

from managers import TextMainButton
from config import HEIGHT_SIZE, CONTEXT
from screens import screen


def create_centered_chained_buttons(screen:SurfaceType,window_width:int,buttons:list[TextMainButton]):

    button_width= window_width /10
    button_height = HEIGHT_SIZE / 10
    spacing = window_width/100
    screen_rect = screen.get_rect()

    button_nb = len(buttons)
    total_bloc_size = (button_nb * button_height) + ((button_nb-1)*spacing)
    y_start = (HEIGHT_SIZE - total_bloc_size) // 2
    list_rects=[]
    for i in range(button_nb):
        y_position = y_start + i * (button_height+spacing)
        rect = pygame.Rect(0,y_position,button_width,button_height)
        rect.centerx = screen_rect.centerx
        list_rects.append(rect)
    return list(zip(list_rects,buttons))


def draw_buttons(screen:SurfaceType, list_rec_buttons:list[tuple[pygame.Rect,TextMainButton]], police:pygame.font.Font):
    for rect,text in list_rec_buttons:
        text_surface = police.render(CONTEXT.read(text), True, (255, 255, 255))
        text_rect = text_surface.get_rect()
        text_rect.center = rect.center
        pygame.draw.rect(screen,(0,128,255),rect,border_radius=5)
        screen.blit(text_surface, text_rect)

def draw_black_screen(screen):
    screen.fill((0,0,0))
