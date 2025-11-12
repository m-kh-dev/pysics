from typing import Any
import pygame as pg


class Transform():
    def __init__(self):
        self.Position = pg.Vector2(0)
        self.Rotation : int = 0
        self.Scale = pg.Vector2(0)
    def transform(self, Vector : pg.Vector2):
        self.Position += Vector
    def set_position(self, position : pg.Vector2):
        self.Position = position
    def rotate(self, angle):
        self.Rotation += angle
    def set_rotation(self, angle):
        self.Rotation = angle
    def set_scale(self, scale : pg.Vector2):
        self.Scale = scale 
    def scale(self, scale : pg.Vector2):
        self.Scale += scale


class Square(pg.sprite.Sprite):
    def __init__(self):
        super(Square, self).__init__()
         
        # Define the dimension of the surface
        # Here we are making squares of side 25px
        self.surf = pg.Surface((25, 25))
         
        # Define the color of the surface using RGB color coding.
        self.surf.fill((0, 200, 255))
        self.rect = self.surf.get_rect()
class Sprite(pg.sprite.Sprite):

    def __init__(self, dx, dy, filename):
        pg.sprite.Sprite.__init__(self)                              

        self.image = pg.image.load(filename).convert_alpha()
        
        # - or shorter -
        self.rect = self.image.get_rect(x=dx, y=dy)
    def draw(self, screen : pg.display):
        screen.blit(self.image, self.rect)
    def get_pos(self) -> pg.Vector2:
        return pg.Vector2(self.rect.x, self.rect.y)
    
class physicsObject():
    def __init__(self):
        self.transform = Transform()
        self.velocity = pg.Vector2(0, 0)
        self.acceleration = pg.Vector2(0, 0)
        self.forces = pg.Vector2(0, 0)
        self.mass = 1.0

    def physics(self, dt):
        self.acceleration = self.forces / self.mass
        self.velocity += self.acceleration * dt
        self.transform.Position += self.velocity * dt
        self.forces = pg.Vector2(0, 0)

    def apply_force(self, force : pg.Vector2):
        self.forces += force
    
    def set_mass(self, mass : float):
        self.mass = mass

    def get_velocity(self) -> pg.Vector2:
        return self.velocity
    
    def set_velocity(self, velocity : pg.Vector2):
        self.velocity = velocity
    
    def get_acceleration(self) -> pg.Vector2:
        return self.acceleration
    
    def set_acceleration(self, acceleration : pg.Vector2):
        self.acceleration = acceleration
    
    def get_position(self) -> pg.Vector2:
        return self.transform.Position
    
    def set_position(self, position : pg.Vector2):
        self.transform.Position = position

    
    
class Actor(Sprite, physicsObject):
    def __init__(self, dx, dy, filename):
        super(Sprite).__init__(dx, dy, filename)
        super(physicsObject).__init__()

    def update(self, dt):
        self.physics(dt)

    def draw(self, screen):
        self.rect.x = self.transform.Position.x
        self.rect.y = self.transform.Position.y
        self.rect.w += 1
        #self.rect.scale_by()
        return super().draw(screen)