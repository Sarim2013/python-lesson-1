import pygame 
screen = pygame.display.set_mode((600, 700))
title = pygame.display.set_caption('Draw')
screen.fill(("yellow"))
pygame.display.update()

class Circle:
    def __init__(self,color,pos,radius,width): #contructor
        self.circle_clr = color
        self.circle_pos = pos
        self.circle_rds = radius
        self.circle_w = width
        self.circle_surface = screen

    def draw(self):
        self.Drawcircle = pygame.draw.circle(self.circle_surface,
                                             self.circle_clr,
                                             self.circle_pos,
                                             self.circle_rds,
                                             self.circle_w
                                             )
#creating object
cb = Circle('blue',(300,350),20,0)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            cb.draw()
            pygame.display.update()