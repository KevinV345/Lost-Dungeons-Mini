import pygame
import math
def get_sprite(spritesheet, coords, sprite_size=(32, 32)):
    x, y = coords  # Coordenadas en la cuadrícula (x, y)
    sprite_rect = pygame.Rect(x * sprite_size[0], y * sprite_size[1], *sprite_size)
    sprite = spritesheet.subsurface(sprite_rect)  # Extrae el área del sprite
    return sprite
import math

def ball_ball(bx1, by1, br1, bx2, by2, br2):
    # Encontramos la distancia entre los dos centros
    x_dist = bx1 - bx2
    y_dist = by1 - by2
    distance = math.sqrt(x_dist**2 + y_dist**2)

    # Probamos colisión
    return (br1 + br2) > distance
def ball_line(bx, by, br, lx1, ly1, lx2, ly2):
    # Largo de la línea
    dist_x = lx1 - lx2
    dist_y = ly1 - ly2
    line_length = math.sqrt(dist_x**2 + dist_y**2)

    # Resolvemos R
    r = ((bx - lx1) * (lx2 - lx1) + (by - ly1) * (ly2 - ly1)) / line_length**2

    # Obtenemos el X e Y más cercano de la línea a la esfera
    closest_x = lx1 + r * (lx2 - lx1)
    closest_y = ly1 + r * (ly2 - ly1)

    # Obtenemos distancia de este punto a la esfera
    dist_to_point_x = closest_x - bx
    dist_to_point_y = closest_y - by
    dist_to_point = math.sqrt(dist_to_point_x**2 + dist_to_point_y**2)

    # Si la distancia es menor o igual al radio de la esfera, es colisión
    return dist_to_point <= br
def rect_ball(x, y, w, h, cx, cy, r):
    x -= w / 2
    y -= h / 2
    px = cx
    if px < x:
        px = x
    if px > x + w:
        px = x + w
    py = cy
    if py < y:
        py = y
    if py > y + h:
        py = y + h
    return math.sqrt((cx - px)**2 + (cy - py)**2) < r
def rect_rect(rx1, ry1, rw1, rh1, rx2, ry2, rw2, rh2):
    # Probamos si los rectángulos se están tocando
    return (rx1 + rw1 / 2 >= rx2 - rw2 / 2 and
            rx1 - rw1 / 2 <= rx2 + rw2 / 2 and
            ry1 + rh1 / 2 >= ry2 - rh2 / 2 and
            ry1 - rh1 / 2 <= ry2 + rh2 / 2)
def point_triangle(tx1, ty1, tx2, ty2, tx3, ty3, px, py):
    a0 = abs((tx2 - tx1) * (ty3 - ty1) - (tx3 - tx1) * (ty2 - ty1))
    a1 = abs((tx1 - px) * (ty2 - py) - (tx2 - px) * (ty1 - py))
    a2 = abs((tx2 - px) * (ty3 - py) - (tx3 - px) * (ty2 - py))
    a3 = abs((tx3 - px) * (ty1 - py) - (tx1 - px) * (ty3 - py))

    # Evaluamos si el punto está dentro del triángulo
    return abs(a1 + a2 + a3 - a0) <= 1 / 256
def point_ball(px, py, bx, by, br):
    # Distancia entre el punto y el centro de la esfera
    x_dist = px - bx
    y_dist = py - by
    distance = math.sqrt(x_dist**2 + y_dist**2)

    # Evaluamos si hay colisión
    return br > distance
def point_rect(px, py, rx, ry, rw, rh):
    halfw = rw / 2.0
    halfh = rh / 2.0

    return (rx - halfw < px < rx + halfw) and (ry - halfh < py < ry + halfh)
def point_point(x1, y1, x2, y2):
    return x1 == x2 and y1 == y2
def point_line(px, py, lx1, ly1, lx2, ly2):
    # Obtenemos la pendiente de la línea
    line_slope = (ly2 - ly1) / (lx2 - lx1)

    # Obtenemos la pendiente entre el punto y el primer punto de la línea
    point_slope = (ly2 - py) / (lx2 - px)

    # Si las pendientes son iguales, el punto está en la línea
    return line_slope == point_slope
def line_line(x1, y1, x2, y2, x3, y3, x4, y4):
    # Encontrar uA y uB
    denominator = (y4 - y3) * (x2 - x1) - (x4 - x3) * (y2 - y1)
    if denominator == 0:
        return False  # Líneas paralelas o coincidentes

    uA = ((x4 - x3) * (y1 - y3) - (y4 - y3) * (x1 - x3)) / denominator
    uB = ((x2 - x1) * (y1 - y3) - (y2 - y1) * (x1 - x3)) / denominator

    return 0 <= uA <= 1 and 0 <= uB <= 1
