import pygame as pg
from pygame.locals import *
#import numpy as np
#import pandas as pd
from objects import *
import random
from numpy import sign

vel = 1

class Player(Sprite):
    def update(self): 
      
    # if left arrow key is pressed 
        if keys[pg.K_LEFT]: 
          
        # decrement in x co-ordinate 
            self.rect.x -= vel 
          
    # if left arrow key is pressed 
        if keys[pg.K_RIGHT]: 
          
        # increment in x co-ordinate 
            self.rect.x += vel 
         
    # if left arrow key is pressed    
        if keys[pg.K_UP]: 
          
        # decrement in y co-ordinate 
            self.rect.y -= vel 
          
    # if left arrow key is pressed    
        if keys[pg.K_DOWN]: 
        # increment in y co-ordinate 
            self.rect.y += vel 
         
        
class Enemay(Sprite):
    def __init__(self, dx, dy, filename, player : Player):
        super().__init__(dx, dy, filename)
        self.player = player
        self.targetpos = player.get_pos()

    def update(self): 
        self.targetpos = self.player.get_pos()
        relpos = self.get_pos() - self.targetpos

        self.rect.x -= sign(relpos.x) * vel /2.0
        self.rect.y -= sign(relpos.y) * vel /2.0

color = (255,255,255) 
# initialize pygame
pg.init()
 
# Define the dimensions of screen object
screen = pg.display.set_mode((800, 600))
pg.display.set_caption("My Board") 

exit = False

p1 = Player(500,500, 'man.png')
p2 = Enemay(200,200, 'theman.png', p1)

 
# paint screen one time
pg.display.flip()

while not exit:
    keys = pg.key.get_pressed()
    screen.fill(color)
    p1.update()
    p1.draw(screen)
    p2.update()
    p2.draw(screen)
    for event in pg.event.get(): 
        if event.type == pg.QUIT: 
            exit = True
  
    pg.display.update() 

pg.quit()
