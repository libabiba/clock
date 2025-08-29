import pygame
import time
import math

def sec(r, t):
    a= t*6
    x = r*math.sin(a)
    y = r*math.cos(a)
    return x+125,y+159

r = 100

width = 250
height = 300

pygame.init()
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Clock")

image = pygame.image.load("clock/media/bg.png")

running = True
cx=125
cy=159
while running:
    screen.fill((255, 255, 255))
    screen.blit(image, (0,0))
    pygame.draw.circle(screen, (255, 255, 255), (cx, cy), r, 3)
    pygame.draw.aaline(screen, (136, 11, 13), start_pos=(125,159), end_pos=sec(r,t=time.localtime().tm_sec))
    print(time.localtime().tm_sec)
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False