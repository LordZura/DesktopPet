import data

def render():
    spriteRect = data.current_sprite.get_rect(center=(100 + data.petX, 100 + data.petY))
    data.screen.blit(data.current_sprite, spriteRect)