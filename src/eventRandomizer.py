
import pygame
import random
import animations

last_event = pygame.time.get_ticks()

blink_delay = 5000
busy = False


def blink():
    animations.startBlink()

def move():
    pass



def update():
    global last_event

    current_time = pygame.time.get_ticks()

    if current_time - last_event >= blink_delay + random.randint(-2000, 2000) and not busy:
        last_event = current_time
        blink()

