
import pygame
import data

sprite_delay = 100

blink_active = False
current_frame = 0
last_sprite = 0


def startBlink():
    global blink_active, current_frame, last_sprite

    if blink_active:
        return

    blink_active = True
    current_frame = 0
    last_sprite = pygame.time.get_ticks()

    data.current_sprite = data.sprite_blink[0]


def update():
    global blink_active, current_frame, last_sprite

    if not blink_active:
        return

    current_time = pygame.time.get_ticks()

    if current_time - last_sprite >= sprite_delay:
        current_frame += 1
        last_sprite = current_time

        if current_frame < len(data.sprite_blink):
            data.current_sprite = data.sprite_blink[current_frame]
        else:
            data.current_sprite = data.sprite_idle
            blink_active = False
