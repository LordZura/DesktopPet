
import os
os.environ["SDL_VIDEODRIVER"] = "x11"
import pygame

import renderer
import eventRandomizer
import animations
import data

clock = pygame.time.Clock()
running = True


def UpdateWindow(changeX, changeY):
    global windowX, windowY
    data.windowX += changeX
    data.windowY += changeY

    data.window.position = (data.windowX, data.windowY)


UpdateWindow(0, 0)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    eventRandomizer.update()
    animations.update()

    data.screen.fill((30, 30, 30))

    renderer.render()

    data.window.flip()

    clock.tick(60)

pygame.quit()
