import pygame
from util import *
from vector import *
from map_data import *


class GroundSprite(pygame.sprite.Sprite):
    def __init__(self, image, position):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=position)


sprites_ground=[]
sprites_whalls=[]
class map:
    def __init__(self):
        self.walls=walls
        self.ground=tiles
        self.w=len(walls)
        self.h=len(walls[0])
        global sprites_ground
        global sprites_whalls
        
        self.walls[1][1]=0
        sprite = pygame.image.load('img/1.png').convert()
        for i in range(int(sprite.get_width()/16)):
            sprites_ground.append(
                [get_sprite(sprite,(i,0),(16,16)),
                get_sprite(sprite,(i,1),(16,16))]
            )
        sprite = pygame.image.load('img/9.png').convert()
        sprite.set_colorkey((255, 0, 255))   
        for i in range(int(sprite.get_width()/16)):
            sprites_whalls.append(
                [get_sprite(sprite,(i,0),(16,16)),
                get_sprite(sprite,(i,1),(16,16))]
            )
                
        self.animacion=0 
        self.cont_animacion=0 

        pass
    def get_colision(self,x,y):
        return {"arriba":8,"abajo":8,"derecha":8,"izquierda":8}
    def solid(self,x,y):
        if x<0 or x>=self.w or y<0 or y>=self.h:
            return True
        match self.ground[x][y]:
            case 6:
                return True
            case 9:
                return True
            case 11:
                return True
            case 12:
                return True
        return self.walls[x][y]>=0;
    def get_tile_pos(self,x,y):
        return VECTOR(int((x+(8))/16),int((y+(8))/16))
    
    
    def draw(self,camera,screen,fps):
        self.cont_animacion+=(30/fps)

        if self.cont_animacion>15:
            self.cont_animacion=0
            if self.animacion==0:
                self.animacion=1
            else:
                self.animacion=0  
        
        i=int((camera.pos.x/16)-(camera.ancho_p/32))-1
        while(i<(camera.pos.x/16)+(camera.ancho_p/32)+1):
            j=int((camera.pos.y/16)-(camera.alto_p/32))-1
            while(j<(camera.pos.y/16)+(camera.alto_p/32)+1):
                #self, screen, sprite, world_pos
                if(i>=0 and j>=0 and i<self.w and j<self.h):
                    camera.draw_sprite(screen,sprites_ground[self.ground[i][j]][self.animacion],(i*16,j*16))
                    if self.walls[i][j]!=-1:
                        camera.draw_sprite(screen,sprites_whalls[self.walls[i][j]][self.animacion],(i*16,j*16))
                else:
                    camera.draw_sprite(screen,sprites_ground[6][self.animacion],(i*16,j*16))
                j+=1
            
            i+=1
    def testear(self,p):
        tp=self.get_tile_pos(p.x,p.y)
        if(not self.solid(tp.x,tp.y)):
            return False
        col=self.get_colision(tp.x,tp.y)
        tp.multiply(16)
        return (p.x>tp.x-col["izquierda"] and p.y>tp.y-col["arriba"] and p.x<tp.x+col["derecha"] and p.y<tp.y+col["abajo"])
        
        
        
def ray_cast(posi_,posf,mapa,players,player):
    posi=VECTOR(posi_.x,posi_.y)
    colision=VECTOR(8, 15)
    mob_que_pego=[]
    while(True):
        dir=vector_subtract(posf,posi).normalize()
        posi.x+=dir.x
        posi.y+=dir.y
        if(mapa.testear(posi)):
            return [posi,mob_que_pego]
        
        if(vector_subtract(posi,posf).get_magnitude()<2):
            return [posi,mob_que_pego]
        

        for p in players:
            if(p==player):
                continue
            if(p.vida<=0):
                continue
            if(posi.x>p.pos.x-(colision.x/2)):
                if(posi.x<p.pos.x+(colision.x/2)):
                    if(posi.y>p.pos.y-(colision.y/2)):
                        if(posi.y<p.pos.y+(colision.y/2)):
                            encontrado=False
                            i=0
                            while(i<len(mob_que_pego)):
                                if(mob_que_pego[i]==p):
                                    encontrado=True
                                    break
                                i+=1
                            
                            if(not encontrado):
                                mob_que_pego.append(p);
                        
        
    
