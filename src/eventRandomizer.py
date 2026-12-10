
import pygame
import random
import animations

event_delay = 3000
last_event = pygame.time.get_ticks()


def blink():
    animations.startBlink()


events = [blink]


def firstEvent():
    random.choice(events)()


def update():
    global last_event

    current_time = pygame.time.get_ticks()

    if current_time - last_event >= event_delay:
        if not animations.blink_active:
            firstEvent()
            last_event = current_time
