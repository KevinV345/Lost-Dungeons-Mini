import heapq
import math
from functools import partial

# Define el número de direcciones (4 o 8) dependiendo de si se permiten diagonales
dire = 8 if 'diag' in globals() else 4

modo = 2  # Se puede ajustar para elegir entre distancias Euclidiana (0), Manhattan (1), Chebyshev (2)


class Node:
    def __init__(self, xPos, yPos, level, priority):
        self.xPos = xPos
        self.yPos = yPos
        self.level = level
        self.priority = priority

    def get_xPos(self):
        return self.xPos

    def get_yPos(self):
        return self.yPos

    def get_level(self):
        return self.level

    def get_priority(self):
        return self.priority

    def update_priority(self, xDest, yDest):
        # A*: f = g + h
        self.priority = self.level + self.estimate(xDest, yDest) * 10

    def next_level(self, i):
        # Movimiento en línea recta (coste 10) o diagonal (coste 14)
        self.level += 10 if dire == 4 else (10 if i % 2 == 0 else 14)

    def estimate(self, xDest, yDest):
        xd = xDest - self.xPos
        yd = yDest - self.yPos
        d = 0
        if modo == 0:  # Distancia Euclidiana
            d = int(math.sqrt(xd * xd + yd * yd))
        elif modo == 1:  # Distancia Manhattan
            d = abs(xd) + abs(yd)
        elif modo == 2:  # Distancia Chebyshev
            d = max(abs(xd), abs(yd))
        return d

    def __lt__(self, other):
        return self.get_priority() < other.get_priority()


def chartovec(c):
    x, y = 0, 0
    if 'diag' in globals():
        if c == '0': x += 1
        elif c == '1': x += 1; y += 1
        elif c == '2': y += 1
        elif c == '3': x -= 1; y += 1
        elif c == '4': x -= 1
        elif c == '5': x -= 1; y -= 1
        elif c == '6': y -= 1
        elif c == '7': x += 1; y -= 1
    else:
        if c == '0': x += 1
        elif c == '1': y += 1
        elif c == '2': x -= 1
        elif c == '3': y -= 1
    return (x, y)


def pathFind(xStart, yStart, xFinish, yFinish, collision):
    # Dirección de movimiento
    if dire == 8:
        dx = [1, 1, 0, -1, -1, -1, 0, 1]
        dy = [0, 1, 1, 1, 0, -1, -1, -1]
    else:
        dx = [1, 0, -1, 0]
        dy = [0, 1, 0, -1]

    # Inicializa las estructuras de datos
    pq = [[], []]
    pqi = 0
    n0 = Node(xStart, yStart, 0, 0)
    n0.update_priority(xFinish, yFinish)
    heapq.heappush(pq[pqi], n0)

    closed_nodes_map = {}
    open_nodes_map = {}
    dir_map = {}

    while pq[pqi]:
        # Extrae el nodo de mayor prioridad
        n0 = heapq.heappop(pq[pqi])
        x, y = n0.get_xPos(), n0.get_yPos()

        closed_nodes_map[(x, y)] = True

        # Si se llega al objetivo
        if x == xFinish and y == yFinish:
            path = ""
            while (x, y) != (xStart, yStart):
                j = dir_map[(x, y)]
                c = str((j + dire // 2) % dire)
                path = c + path
                x += dx[j]
                y += dy[j]

            return [chartovec(c) for c in path]

        # Genera los movimientos (hijos) posibles
        for i in range(dire):
            xdx, ydy = x + dx[i], y + dy[i]

            if not collision(xdx, ydy) and (xdx, ydy) not in closed_nodes_map:
                m0 = Node(xdx, ydy, n0.get_level(), n0.get_priority())
                m0.next_level(i)
                m0.update_priority(xFinish, yFinish)

                if (xdx, ydy) not in open_nodes_map or open_nodes_map[(xdx, ydy)] > m0.get_priority():
                    open_nodes_map[(xdx, ydy)] = m0.get_priority()
                    heapq.heappush(pq[pqi], m0)
                    dir_map[(xdx, ydy)] = (i + dire // 2) % dire

    return []  # No se encontró una ruta
