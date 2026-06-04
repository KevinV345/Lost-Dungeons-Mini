import pygame
import math

class GroundSprite(pygame.sprite.Sprite):
    def __init__(self, image, position, scale=1.0, flip_x=False, flip_y=False, angle=0):
        super().__init__()
        
        # Guarda la imagen original para referencia
        self.original_image = image
        
        # Aplica el escalado
        self.image = pygame.transform.scale(image, 
            (int(image.get_width() * scale), int(image.get_height() * scale)))
        
        # Aplica el volteado
        if flip_x or flip_y:
            self.image = pygame.transform.flip(self.image, flip_x, flip_y)
        
        # Aplica la rotación (si el ángulo es diferente de 0)
        if angle != 0:
            self.image = pygame.transform.rotate(self.image, angle)
        
        # Ajusta el rectángulo después de la rotación y centrarlo en la posición original
        self.rect = self.image.get_rect(center=position)
        self.original_rect = self.original_image.get_rect(center=position)  # Guarda el rect original para referencia

class Camera:
    def __init__(self, pos=(0, 0), scale=1.0):
        self.pos = pygame.Vector2(pos)  # Posición de la cámara (x, y)
        self.scale = scale              # Escala de la cámara (zoom)
        self.sprite_group = pygame.sprite.Group()

    # Método para limpiar la pantalla con un color
    def clear(self, screen, color=(0, 0, 0)):
        screen.fill(color)

    # Método para actualizar la cámara (podrías agregarle lógica si es necesario)
    def update(self,screen):
        self.sprite_group.draw(screen)
        self.sprite_group.empty()

    def draw_rect(self,screen,color,world_pos,ancho,alto):
        ancho*=self.scale
        alto*=self.scale
        screen_center = (screen.get_width()/2, screen.get_height()/2)
        adjusted_pos = ((world_pos) - self.pos) * self.scale + screen_center
        
        pygame.draw.rect(screen, color, (adjusted_pos.x, adjusted_pos.y, ancho, alto))
    # Método para dibujar un sprite con la cámara aplicada
    def draw_sprite(self, screen, sprite_image, world_pos, flip_x=False, flip_y=False,angle=0):
        screen_center = (screen.get_width()/2, screen.get_height()/2)
        

        
        adjusted_pos = ((world_pos) - self.pos) * self.scale + screen_center

            
        # Create a sprite with the adjusted position
        sprite = GroundSprite(
            sprite_image,
            adjusted_pos,
            scale=self.scale,  # Apply the scale from the camera
            flip_x=flip_x,  # Set if flipping is needed
            flip_y=flip_y,   # Set if flipping is needed
            angle=angle
        )
        self.sprite_group.add(sprite)
        

        # Draw all sprites in the group onto the screen
        
        
        
        
        
        
        
        
        
        
        
        

    # Setter para la posición de la cámara
    def set_pos(self, x, y):
        self.pos = pygame.Vector2(x, y)

    # Getter para la posición de la cámara
    def get_pos(self):
        return self.pos.x, self.pos.y

    # Setter para la escala de la cámara
    def set_scale(self, scale):
        self.scale = scale

    # Getter para la escala de la cámara
    def get_scale(self):
        return self.scale

    # Método para establecer el tamaño de la pantalla
    def set_screen_size(self, size):
        self.screen_size = pygame.Vector2(size)
    def set_alto(self,alto_,screen):
        self.alto_p=alto_
        self.ancho_=alto_*(screen.get_width()/screen.get_height())
        self.alto_p=math.ceil(alto_)
        self.ancho_p=math.ceil(self.ancho_)
        self.scale=screen.get_width()/self.ancho_
        