
import os
os.environ["SDL_VIDEODRIVER"] = "x11"
import pygame

pygame.init()

window = pygame.Window("Desktop Pet", (640, 480))
screen = window.get_surface()
pygame.display.set_caption("Pet")

windowX, windowY = window.position

clock = pygame.time.Clock()
running = True

def UpdateWindow(changeX, changeY):
    global windowX, windowY
    windowX += changeX
    windowY += changeY

    window.position = (windowX, windowY)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                UpdateWindow(-10, 0)

    screen.fill((30, 30, 30))

    pygame.draw.circle(screen, (255, 165, 40), (300, 220), 20)

    window.flip() 

    clock.tick(60)



pygame.quit()