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