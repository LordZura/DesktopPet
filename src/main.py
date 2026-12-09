import os
os.environ["SDL_VIDEODRIVER"] = "x11"
import pygame
from pathlib import Path

assets = Path(__file__).parent / "assets"

pygame.init()


window = pygame.Window("Desktop Pet", (200, 200))
screen = window.get_surface()
pygame.display.set_caption("Pet")


windowX, windowY = window.position


sprite_idle = pygame.image.load(assets / "Character" / "Idle" / "0.png").convert_alpha()

sprite_idle = pygame.transform.scale_by(sprite_idle, 4)

petX = 0
petY = 0

clock = pygame.time.Clock()
running = True

def UpdateWindow(changeX, changeY):
    global windowX, windowY
    windowX += changeX
    windowY += changeY

    window.position = (windowX, windowY)

UpdateWindow(0, 0)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                UpdateWindow(-10, 0)

    screen.fill((30, 30, 30))

    spriteRect = sprite_idle.get_rect(center=(100 + petX, 100 + petY))

    screen.blit(sprite_idle, spriteRect)

    window.flip() 

    clock.tick(60)



pygame.quit()