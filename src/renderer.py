import data

def render():
    spriteRect = data.sprite_idle.get_rect(center=(100 + data.petX, 100 + data.petY))
    data.screen.blit(data.sprite_idle, spriteRect)