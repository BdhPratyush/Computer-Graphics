import math
import pygame
import sys


pygame.init()

WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("MidPoint Ellipse Algorithm")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def midpoint_ellipse_algorithm(x_center, y_center, rx, ry):
    x = 0
    y = ry

    rx_sq = rx * rx
    ry_sq = ry * ry

    P1 = ry_sq - (rx_sq * ry) + (0.25 * rx_sq)
    dx = 2 * ry_sq * x
    dy = 2 * rx_sq * y

    while dx < dy:
        screen.set_at((x_center + x, y_center + y), WHITE)
        screen.set_at((x_center - x, y_center + y), WHITE)
        screen.set_at((x_center + x, y_center - y), WHITE)
        screen.set_at((x_center - x, y_center - y), WHITE)

        x += 1
        dx += 2 * ry_sq

        if P1 < 0:
            P1 += ry_sq + dx
        else:
            y -= 1
            dy -= 2 * rx_sq
            P1 += ry_sq + dx - dy

    P2 = (ry_sq) * ((x + 0.5) ** 2) + (rx_sq) * ((y - 1) ** 2) - (rx_sq * ry_sq)

    while y != 0:
        screen.set_at((x_center + x, y_center + y), WHITE)
        screen.set_at((x_center - x, y_center + y), WHITE)
        screen.set_at((x_center + x, y_center - y), WHITE)
        screen.set_at((x_center - x, y_center - y), WHITE)

        y -= 1
        dy -= 2 * rx_sq

        if P2 > 0:
            P2 += rx_sq - dy
        else:
            x += 1
            dx += 2 * ry_sq
            P2 += rx_sq - dy + dx


def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        midpoint_ellipse_algorithm(250, 250, 200, 100)
        pygame.display.flip()


if __name__ == "__main__":
    main()
