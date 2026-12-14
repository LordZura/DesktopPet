
import os
import sys
if sys.platform.startswith("linux"):
    os.environ["SDL_VIDEODRIVER"] = "x11"
import pygame

import renderer
import eventRandomizer
import animations
import data
import windowUpdate

clock = pygame.time.Clock()
running = True



windowUpdate.UpdateWindow(0, 0)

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
