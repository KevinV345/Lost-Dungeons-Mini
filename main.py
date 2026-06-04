import pygame
import random
from vector import *
from camera import *
from player import *
from mapa import *
from interface import *
fps=30
pygame.init()
info = pygame.display.Info()
SCREEN_WIDTH = info.current_w
SCREEN_HEIGHT = info.current_h
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
#screen = pygame.display.set_mode((400,300), pygame.RESIZABLE)
clock = pygame.time.Clock()
# Crear cámara
camera = Camera((0,0),1)
camera.set_alto(128,screen)










mapa=map()
p=None
players=None
kills=0
def iniciar_players():
    global players
    global p
    global kills
    kills=0
    players=[]
    for i in range(500):
        pos=VECTOR(random.randint(0,mapa.w),random.randint(0,mapa.h))
        while(mapa.solid(pos.x,pos.y)):
            pos=VECTOR(random.randint(0,mapa.w),random.randint(0,mapa.h))
        pos.multiply(16)    
        players.append(player(pos,random.randint(0,42),random.randint(0,3),2))
        pass
    p=player(VECTOR(256,2512),11,2)
    p.is_player=True
    players.append(p)
iniciar_players()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit(1)
        elif event.type == pygame.VIDEORESIZE:
            # Actualizar el tamaño de la pantalla cuando se redimensiona
            screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            camera.set_alto(128,screen)
    camera.clear(screen,(60,116,31))
    if button(screen,camera,"Jugar",(camera.ancho_p/2)-40,(camera.alto_p/2)-32,80,30):
        break;
    if button(screen,camera,"Salir",(camera.ancho_p/2)-40,(camera.alto_p/2)+2 ,80,30):
        exit(1)
    pygame.display.flip()
    clock.tick(fps)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit(1)
        elif event.type == pygame.VIDEORESIZE:
            # Actualizar el tamaño de la pantalla cuando se redimensiona
            screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            camera.set_alto(128,screen)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            p.ataque=True
    p.control(fps,mapa,screen,camera)


    for i in players:
        if i.vida<=0:
            if p!=i:
                players.remove(i)
                kills+=1

                

    
    for pp in players:
        if distance(pp.pos,camera.pos)>250:
            continue
        if(pp!=p):
            pp.ia(fps,mapa,p)
        pp.update(fps,mapa,players,p)
    camera.set_pos(p.pos.x,p.pos.y)
            
            
    # Limpiar pantalla
    camera.clear(screen, (255, 255, 255))
    # Dibujar el sprite usando la cámara
    mapa.draw(camera,screen,fps)

    listids=[]
    cont=0
    for p in players:
        if distance(p.pos,camera.pos)<=250:
            listids.append([p.pos.y,cont])
        cont+=1
    listids.sort(key=lambda p: p[0])
    for id in listids:
        players[id[1]].draw(camera,screen)
    
    # Actualizar pantalla
    camera.update(screen)
    for id in listids:
        players[id[1]].vida
        pos=pygame.Vector2(players[id[1]].pos.x,players[id[1]].pos.y)
        pos.x-=11
        pos.y-=15
        camera.draw_rect(screen,(0,0,0),pos,21,4)
        pos.x+=0.5
        pos.y+=0.5
        camera.draw_rect(screen,(255,50,5),pos,(players[id[1]].vida/100)*20,3)
    
    if(p.vida>0):
        text(screen,camera,"Puntos:"+str(kills),camera.ancho_p/2,4,10)
    
    if button(screen,camera,"ajustes",4,4,30,10):
        bjp=True
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit(1)
                elif event.type == pygame.VIDEORESIZE:
                    # Actualizar el tamaño de la pantalla cuando se redimensiona
                    screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
                    camera.set_alto(128,screen)
            camera.clear(screen,(60,116,31))
            if button(screen,camera,"fps:"+str(fps),(camera.ancho_p/2)-40,(camera.alto_p/2)-49,80,30):
                if bjp:
                    bjp=False
                    if fps==30:
                        fps=60
                    else:
                        fps=30
            else:
                bjp=True
            if button(screen,camera,"Reiniciar",(camera.ancho_p/2)-40,(camera.alto_p/2)-15 ,80,30):
                iniciar_players()
                break
            if button(screen,camera,"Salir",(camera.ancho_p/2)-40,(camera.alto_p/2)+19 ,80,30):
                exit(1)
            if button(screen,camera,"Aceptar",camera.ancho_p-34,camera.alto_p-14,30,10):
                break
            pygame.display.flip()
            clock.tick(fps)

    
    
    
    if p.vida<=0:
        text(screen,camera,"Perdiste, puntos:"+str(kills),camera.ancho_p/2,18+10,30)
        if button(screen,camera,"Reiniciar",(camera.ancho_p/2)-40,(camera.alto_p/2)-32+10,80,30):
            iniciar_players()
        if button(screen,camera,"Salir",(camera.ancho_p/2)-40,(camera.alto_p/2)+2 +10,80,30):
            exit(1)
    
    
    
    
    
    
    
    
    
    pygame.display.flip()
    clock.tick(fps)

pygame.quit()
