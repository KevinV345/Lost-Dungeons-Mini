import pygame
from vector import *

# Definir colores
inactive_color = (100, 100, 100)
active_color = (150, 150, 150)
font_color = (0, 0, 0)

# Definir una función de botón
def text(screen,camera, text, x, y,font_size=10):
    x*=camera.scale 
    y*=camera.scale 
    font_size*=camera.scale 
    font = pygame.font.SysFont(None, int(round(font_size)))
    # Renderiza el texto del botón
    text_surface = font.render(text, True, font_color)
    
    text_rect = text_surface.get_rect(center=(x , y ))
    screen.blit(text_surface, text_rect)
    


def button(screen,camera, text, x, y, w, h,font_size=10):
    r=False
    w*=camera.scale
    h*=camera.scale
    x*=camera.scale 
    y*=camera.scale 
    font_size*=camera.scale 
    
    
    mouse=pygame.mouse.get_pos()    
    font = pygame.font.SysFont(None, int(round(font_size)))
    click = pygame.mouse.get_pressed()  # Obtiene el estado del clic

    # Cambiar el color del botón si el mouse está sobre él
    if mouse[0]>x and mouse[0]<x+w and mouse[1]>y and mouse[1]<y+h:
        pygame.draw.rect(screen, active_color, (x, y, w, h))
        pygame.draw.rect(screen, font_color, (x, y, w, h),round(camera.scale))
        if click[0] == 1:
            r= True  # Devuelve True si el botón es presionado
    else:
        pygame.draw.rect(screen, inactive_color, (x, y, w, h))
        pygame.draw.rect(screen, font_color, (x, y, w, h),round(camera.scale))

    # Renderiza el texto del botón
    text_surface = font.render(text, True, font_color)
    text_rect = text_surface.get_rect(center=(x + w // 2, y + h // 2))
    screen.blit(text_surface, text_rect)
    
    

    return r  # Devuelve False si no se presiona el botón
