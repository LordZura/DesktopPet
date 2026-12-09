import pygame
from pathlib import Path


assets = Path(__file__).parent / "assets"

pygame.init()


window = pygame.Window("Desktop Pet", (200, 200))
screen = window.get_surface()
pygame.display.set_caption("Pet")


windowX, windowY = window.position


sprite_idle = pygame.image.load(assets / "Character" / "Idle" / "0.png").convert_alpha()
sprite_blink = [
    pygame.image.load(assets / "Character" / "Blink" / "Blink1.png").convert_alpha(),
    pygame.image.load(assets / "Character" / "Blink" / "Blink2.png").convert_alpha(),
    pygame.image.load(assets / "Character" / "Blink" / "Blink3.png").convert_alpha(),
    pygame.image.load(assets / "Character" / "Blink" / "Blink4.png").convert_alpha(),
    pygame.image.load(assets / "Character" / "Blink" / "Blink5.png").convert_alpha(),
    pygame.image.load(assets / "Character" / "Blink" / "Blink6.png").convert_alpha(),
]


sprite_idle = pygame.transform.scale_by(sprite_idle, 4)
sprite_blink = [
    pygame.transform.scale_by(sprite, 4)
    for sprite in sprite_blink
]

current_sprite = sprite_idle

petX = 0
petY = 0