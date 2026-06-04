import pygame
from vector import *
from mapa import *
from util import *
from pathfind import *
sprite=False
espadas=None
espadas_ataque=None
espadazos=None
class player:

    def __init__(self,pos,id,espada_id,vel=3):
        global sprite
        global espadas
        global espadas_ataque
        global espadazo
        global espadazos
        if not sprite:
            sprite = pygame.image.load('img/20.png').convert()
            sprite.set_colorkey((255, 0, 255))
            espadas = pygame.image.load('img/21.png').convert()
            espadas.set_colorkey((255, 0, 255))
            espadas_ataque = pygame.image.load('img/22.png').convert()
            espadas_ataque.set_colorkey((255, 0, 255))
            espadazo = pygame.image.load('img/16.png')
            espadazos=[]
            espadazos.append(get_sprite(espadazo,(0,0)))
            espadazos.append(get_sprite(espadazo,(1,0)))
            espadazos.append(get_sprite(espadazo,(2,0)))
        self.is_player=False
        self.pos=pos
        self.sprites=[]
        self.sprites.append(get_sprite(sprite,(0,id)))
        self.sprites.append(get_sprite(sprite,(1,id)))
        self.sprites.append(get_sprite(sprite,(2,id)))
        self.sprites.append(get_sprite(sprite,(3,id)))
        self.set_espada(espada_id)
        self.vida=100
        self.velocidad=vel
        self.cont_atacar=0
        
        self.cont_curacion=0
        
        
        self.animation=0
        self.animation_cont=0
        self.vel=VECTOR(0,0)
        self.flip=False
        self.caminando=False
        self.ataque=False
        self.primer_ataque=False
        self.skin=id
        self.dir=VECTOR(0,0)
        self.angulo_ataque=None
        self.animacion_ataque=-45
        self.vio_al_jugador=False
        self.punto_a_buscar=False
        self.linea_directa_al_player=False
        
        pass
    def set_espada(self,id):
        self.espada_id=id
        self.espada=get_sprite(espadas,(id,0),(8,16))
        self.espada_a=get_sprite(espadas_ataque,(id,0),(7,espadas_ataque.get_height()))
    def ia(self,fps,mapa,player):
        if self.vida<=0:
            return
        
        self.cont_atacar+=(30/fps)
        if distance(self.pos,player.pos)<32:
            self.vio_al_jugador=True
        if not self.vio_al_jugador:
            return
        pdpr=ray_cast(self.pos,player.pos,mapa,[player],self)[0]
        if(distance(pdpr,player.pos)<=2):
            self.dir=vector_subtract(player.pos,self.pos)
            self.punto_a_buscar=False
            self.linea_directa_al_player=True
        else:
            self.linea_directa_al_player=False
        if distance(self.pos,player.pos)<16:
            self.dir.x=0
            self.dir.y=0
            if self.cont_atacar>=30 and not self.ataque and self.angulo_ataque==None:
                self.angulo_ataque=vector_subtract(self.pos,player.pos).get_angle()
                self.ataque=True
                self.primer_ataque=True
                self.cont_atacar=0
        pass
    def update(self,fps,mapa,players,player):
        if self.vida<=0:
            return
        self.cont_curacion+=(30/fps)
        if(self.cont_curacion>=150):
            if self.vida<100:
                self.vida+=(30/fps)
        
        self.dir.normalize()
        self.dir.multiply((30/fps))
        colision=VECTOR(8, 15)
        for k in range(self.velocidad):
            
            if not self.linea_directa_al_player  and self.vio_al_jugador:
                if self.punto_a_buscar and distance(self.punto_a_buscar,self.pos)<2:
                    self.punto_a_buscar=False
                if(self.punto_a_buscar):
                    self.dir=vector_subtract(self.punto_a_buscar,self.pos)
                else:
                    tpi=mapa.get_tile_pos(self.pos.x,self.pos.y)
                    tpf=mapa.get_tile_pos(player.pos.x,player.pos.y)
                    def col(x,y):
                        return mapa.solid(x,y)
                    ruta=pathFind(tpi.x,tpi.y,tpf.x,tpf.y,col)
                    if len(ruta)!=0:
                        tpi.x+=ruta[0][0]
                        tpi.y+=ruta[0][1]
                        tpi.x=int(tpi.x)
                        tpi.y=int(tpi.y)
                        tpi.x*=16
                        tpi.y*=16
                        self.punto_a_buscar=tpi
                    else:
                        self.dir.x=0
                        self.dir.y=0
                    
                    
                    
                    
                    
            pos_t=VECTOR((self.pos.x+8)/16,(self.pos.y+8)/16)
            i=int(pos_t.x-2)
            while(i<=pos_t.x+4):
                j=int(pos_t.y-2)
                while(j<=pos_t.y+4):
                    flag=False
                    if(i>=0 and j>=0 and i<mapa.w and j<mapa.h):
                        if(mapa.solid(i,j)):
                            flag=True
                    else:
                        flag=True
                    if(flag):


                        col=mapa.get_colision(i,j)
                        xs=i*16
                        ys=j*16
                        
                        if(((int)((self.pos.x+self.dir.x)+(colision.x/2))>xs-col["izquierda"]) and
                            ( (int)((self.pos.x+self.dir.x)-(colision.x/2))<xs+col["derecha"]) and
                            ( (int)((self.pos.y      )+(colision.y/2))>ys-col["arriba"]) and
                            ( (int)((self.pos.y      ))<ys+col["abajo"])   
                        ):
                            #self.pos.x-=self.dir.x
                            self.dir.x=0
                        
                        if(((int)((self.pos.x      )+(colision.x/2))>xs-col["izquierda"])and
                            ( (int)((self.pos.x      )-(colision.x/2))<xs+col["derecha"])and
                            ( (int)((self.pos.y+self.dir.y)+(colision.y/2))>ys-col["arriba"])and
                            ( (int)((self.pos.y+self.dir.y))<ys+col["abajo"])    
                        ):
                            #self.pos.y-=self.dir.y
                            self.dir.y=0
                        




                    
                    j+=1
                
                i+=1
            
            self.dir.normalize()
            self.dir.multiply((30/fps))
            self.pos.x+=self.dir.x
            self.pos.y+=self.dir.y
        self.animation_cont+=1
        if(self.animation_cont>=fps*0.25):
            self.animation_cont=0
            self.animation+=1
            if self.animation>=2:
                self.animation=0
        
        if self.dir.x>0:
            self.flip=False
        if self.dir.x<0:
            self.flip=True
        self.caminando=self.dir.get_magnitude()!=0
        if self.ataque:
            if self.primer_ataque:
                self.primer_ataque=False    
                v=VECTOR(25,0)
                v.rotate(self.angulo_ataque)        
                v.x+=self.pos.x
                v.y+=self.pos.y
                r=None
                if self.is_player:
                    r=ray_cast(self.pos,v,mapa,players,self)
                else:
                    r=ray_cast(self.pos,v,mapa,[player],self)
                                
                if(len(r[1])!=0):
                    r[1][0].vida-=5
                    r[1][0].cont_curacion=0
                    self.cont_curacion=0
                
                
            self.flip=(self.angulo_ataque>0);
            self.animacion_ataque+=12*(30/fps)
            if self.animacion_ataque>=45:
                self.animacion_ataque=-45
                self.ataque=False
                self.angulo_ataque=None
        
    def control(self,fps,mapa,screen,camera):
        if self.vida<=0:
            return
        
        
        
        if self.ataque and self.angulo_ataque==None:
            mouse=pygame.mouse.get_pos()
            mouse_pos=VECTOR( ((mouse[0])-(screen.get_width ()/2))/camera.scale,((mouse[1])-(screen.get_height()/2))/camera.scale   )
            mouse_pos.x+=camera.pos.x
            mouse_pos.y+=camera.pos.y
            self.primer_ataque=True
            
            self.angulo_ataque=vector_subtract(camera.pos,mouse_pos).get_angle()
        
        
        self.dir=VECTOR(0,0)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.dir.y-=1
        if keys[pygame.K_s]:
            self.dir.y+=1
        if keys[pygame.K_a]:
            self.dir.x-=1
        if keys[pygame.K_d]:
            self.dir.x+=1


        pass
    def draw(self,camera,screen):
        if self.vida<=0:
            return
        
        
        id=self.animation
        if self.caminando:
            id+=2
        camera.draw_sprite(screen, self.sprites[id], pygame.Vector2(self.pos.x,self.pos.y),flip_x=self.flip)

        if self.ataque:      
            espada_pos=pygame.Vector2(self.pos.x,self.pos.y)
            ang=self.angulo_ataque
            if self.flip:
                ang+=(((self.animacion_ataque)));
            else:
                ang+=(-self.animacion_ataque);
            
            
            camera.draw_sprite(screen, self.espada_a, espada_pos,flip_x=self.flip,angle=ang)
            if self.flip:
                ang-=90
            else:
                ang+=90
            camera.draw_sprite(screen, espadazos[int((self.animacion_ataque+45)/90 *3)], espada_pos,flip_x=self.flip,angle=ang)
        else:
            espada_pos=pygame.Vector2(self.pos.x,self.pos.y)
            if self.flip:
                espada_pos.x+=-9
            else:
                espada_pos.x+= 9
                
            espada_pos.y-=4
            camera.draw_sprite(screen, self.espada, espada_pos,flip_x=self.flip)
        
        pass
