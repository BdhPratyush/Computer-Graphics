import math
import pygame
import sys


pygame.init()

WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("MidPoint Circle Algorithm")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def midpoint_circle_algorithm(x_center, y_center, radius):

    x = 0
    y = radius

    P0 = 1 - radius
    while x <= y:
        screen.set_at((x_center + x, y_center + y), WHITE)
        screen.set_at((x_center + x, y_center - y), WHITE)
        screen.set_at((x_center - x, y_center + y), WHITE)
        screen.set_at((x_center - x, y_center - y), WHITE)
        screen.set_at((x_center + y, y_center + x), WHITE)
        screen.set_at((x_center + y, y_center - x), WHITE)
        screen.set_at((x_center - y, y_center + x), WHITE)
        screen.set_at((x_center - y, y_center - x), WHITE)

        x = x + 1
        if P0 < 0:
            y = y
            P0 = P0 + 2 * x + 1
        else:
            y = y - 1
            P0 = P0 + 2 * x - 2 * y + 1


def midpoint_half_circle_algorithm(x_center, y_center, radius):

    x = 0
    y = radius

    P0 = 1 - radius
    while x <= y:
        screen.set_at((x_center + x, y_center + y), WHITE)
        screen.set_at((x_center + y, y_center + x), WHITE)
        screen.set_at((x_center - y, y_center + x), WHITE)
        screen.set_at((x_center - x, y_center + y), WHITE)

        x = x + 1
        if P0 < 0:
            y = y
            P0 = P0 + 2 * x + 1
        else:
            y = y - 1
            P0 = P0 + 2 * x - 2 * y + 1


def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        midpoint_circle_algorithm(400, 300, 200)
        midpoint_circle_algorithm(310, 250, 50)
        midpoint_circle_algorithm(490, 250, 50)
        midpoint_half_circle_algorithm(400, 320, 120)

        pygame.display.flip()


if __name__ == "__main__":
    main()
