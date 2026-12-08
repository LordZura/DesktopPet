import pygame

pygame.init()

screen = pygame.display.set_mode((640, 480))
print(pygame.display.get_driver())
pygame.display.set_caption("Pet")

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))

    pygame.draw.circle(screen, (255, 165, 40), (300, 220), 20)

    pygame.display.flip() 

    clock.tick(60)

pygame.quit()