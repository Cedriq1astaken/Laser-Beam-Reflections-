import pygame, sys, random
from math import sqrt
from pygame.locals import *

import Beam
import LightMovement

pygame.init()

# Colours
BACKGROUND = (0, 0, 0)

# Ellipses Properties
a = 4
b = 1
r = 375
axes = (r/sqrt(a), r/sqrt(b))

# Game Setup
FPS = 60
fpsClock = pygame.time.Clock()
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800

WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Laser Beam Reflections')

# Points
points = Beam.reflection(a, b, r, 0, r, 1.4, 5.5)

# The main function that controls the game
def main():
    looping = True
    i = 1
    t = 0
    trail = []
    speed = 5

    # The main game loop
    while looping:
        #Put ellipse
        # Get inputs
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        # Processing
        # This section will be built out later

        # Render elements of the game
        WINDOW.fill(BACKGROUND)
        pygame.draw.ellipse(WINDOW, (0, 0, 0), (WINDOW_WIDTH/2 - axes[0], WINDOW_HEIGHT/2 - axes[1], 2 * axes[0], 2 * axes[1]), width=1)



        p1 = points[i]
        p0 = points[i - 1]
        distance = sqrt((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2)
        total_frames = max(1, int(distance / speed))

        x, y = LightMovement.move(i, t, points, total_frames)
        trail.append((x, y))

        pygame.draw.circle(WINDOW, (64, 224, 208), (WINDOW_WIDTH/2 - x, WINDOW_HEIGHT/2 - y), 2)
        for j in range(len(trail) - 1):
            start_pos = (round(WINDOW_WIDTH/2 - trail[j][0]), round(WINDOW_HEIGHT/2 - trail[j][1]))
            end_pos = (round(WINDOW_WIDTH/2 - trail[j+1][0]), round(WINDOW_HEIGHT/2 - trail[j + 1] [1]))

            red = 64 * j / (4 * len(trail))
            green = 224 * j / (2 * len(trail))
            blue = 208 * j / (4 * len(trail))

            pygame.draw.line(WINDOW, (red, green, blue), start_pos,end_pos, width=1)
        t += 1


        if t > total_frames:
            t = 0
            i += 1
            speed = max(speed + 0.5, 200)
        if len(trail) > speed * 8: trail.pop(0)
        pygame.display.update()
        fpsClock.tick(FPS)


main()