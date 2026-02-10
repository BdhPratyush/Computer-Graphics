import pygame
import sys
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Transformation")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)


# -------------------------------
# 2D Transformation
# -------------------------------
def bla(x1, y1, x2, y2, color):
    x1 = int(x1)
    y1 = int(y1)
    x2 = int(x2)
    y2 = int(y2)

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1

    x, y = x1, y1

    if dx > dy:
        p = 2 * dy - dx
        for i in range(dx):
            screen.set_at((x, y), color)
            x += sx
            if p < 0:
                p += 2 * dy
            else:
                y += sy
                p += 2 * dy - 2 * dx
    else:
        p = 2 * dx - dy
        for i in range(dy):
            screen.set_at((x, y), color)
            y += sy
            if p < 0:
                p += 2 * dx
            else:
                x += sx
                p += 2 * dx - 2 * dy


# -------------------------------
# Transformations
# -------------------------------
def translation(x1, y1, x2, y2, tx, ty, color):
    bla(x1 + tx, y1 + ty, x2 + tx, y2 + ty, color)


def scaling(x1, y1, x2, y2, sx, sy, xc, yc, color):
    nx1 = (x1 - xc) * sx + xc
    ny1 = (y1 - yc) * sy + yc
    nx2 = (x2 - xc) * sx + xc
    ny2 = (y2 - yc) * sy + yc
    bla(nx1, ny1, nx2, ny2, color)


def rotation(x1, y1, x2, y2, angle, xc, yc, color):
    rad = math.radians(angle)
    c = math.cos(rad)
    s = math.sin(rad)

    nx1 = (x1 - xc) * c - (y1 - yc) * s + xc
    ny1 = (x1 - xc) * s + (y1 - yc) * c + yc
    nx2 = (x2 - xc) * c - (y2 - yc) * s + xc
    ny2 = (x2 - xc) * s + (y2 - yc) * c + yc

    bla(nx1, ny1, nx2, ny2, color)


def reflection(x1, y1, x2, y2, axis, color):
    if axis == "X":
        ny1 = HEIGHT - y1
        ny2 = HEIGHT - y2
        bla(x1, ny1, x2, ny2, color)

    elif axis == "Y":
        nx1 = WIDTH - x1
        nx2 = WIDTH - x2
        bla(nx1, y1, nx2, y2, color)


# -------------------------------
# Main Loop
# -------------------------------
def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill(BLACK)

        # Original line
        x1, y1 = 300, 250
        x2, y2 = 450, 350

        bla(x1, y1, x2, y2, WHITE)

        translation(x1, y1, x2, y2, 200, -120, RED)

        scaling(x1, y1, x2, y2, 2, 2, 500, 350, GREEN)

        rotation(x1, y1, x2, y2, 45, 350, 275, BLUE)

        reflection(x1, y1, x2, y2, "Y", YELLOW)

        pygame.display.flip()


if __name__ == "__main__":
    main()
