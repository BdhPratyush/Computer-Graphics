import math
import pygame
import sys


pygame.init()

WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bresenham Line ALGORITHM")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def bla(x1, y1, x2, y2):
    change_in_x = x2 - x1
    change_in_y = y2 - y1
    if x2 > x1:
        lx = 1
    else:
        lx = -1

    if y2 > y1:
        ly = 1
    else:
        ly = -1

    x = x1
    y = y1
    if abs(change_in_x) > abs(change_in_y):
        p = 2 * abs(change_in_y) - abs(change_in_x)
        for _ in range(abs(change_in_x)):
            x = x + lx
            if p < 0:
                p = p + 2 * abs(change_in_y)
            else:
                y = y + ly
                p = p + 2 * abs(change_in_y) - 2 * abs(change_in_x)
            screen.set_at((x, y), WHITE)
    else:
        p = 2 * abs(change_in_x) - abs(change_in_y)
        for _ in range(abs(change_in_y)):
            y = y + ly
            if p < 0:
                p = p + 2 * abs(change_in_x)
            else:
                x = x + lx
                p = p + 2 * abs(change_in_x) - 2 * abs(change_in_y)
            screen.set_at((x, y), WHITE)


def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # screen.fill((180, 75, 40))
        bla(20, 10, 400, 500)
        # bla(20, 10, 780, 10)
        # bla(20, 10, 20, 400)
        # bla(780, 10, 780, 400)
        # bla(20, 400, 780, 400)

        # bla(400, 10, 400, 400)

        # bla(20, 110, 180, 110)
        # bla(20, 300, 180, 300)
        # bla(180, 110, 180, 300)

        # bla(780, 110, 620, 110)
        # bla(780, 300, 620, 300)
        # bla(620, 110, 620, 300)

        # bla(20, 165, 120, 165)
        # bla(20, 245, 120, 245)
        # bla(120, 165, 120, 245)

        # bla(780, 165, 680, 165)
        # bla(780, 245, 680, 245)
        # bla(680, 165, 680, 245)

        pygame.display.flip()


if __name__ == "__main__":
    main()
