import math
import pygame
import sys 


pygame.init()

WIDTH , HEIGHT = 800,600

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("DDA ALGORITHM")

WHITE = (255,255,255)
BLACK = (0,0,0)
def dda(x1,y1,x2,y2):
    change_in_x  = (x2-x1)
    change_in_y = (y2-y1)
    if abs(change_in_x) > abs(change_in_y):
        step = abs(change_in_x)
    else:
        step = abs(change_in_y)
    
    increment_in_x = change_in_x /step
    increment_in_y = change_in_y / step

    x = x1 
    y = y1
    for _ in range(math.ceil(step)):
        x = x + increment_in_x
        y = y + increment_in_y
        screen.set_at((round(x),round(y)),WHITE)

def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # screen.fill((180,75,40)) 
        dda(20,20,400,400)
        # dda(400,100,100,300)
        # dda(100,300,700,300)
        # dda(100,500,700,500)
        # dda(100,500,100,300)
        # dda(700,500,700,300)
        # dda(375,500,375,400)
        # dda(425,500,425,400)
        # dda(375,400,425,400)


        pygame.display.flip()




if __name__ == "__main__":
    main()


