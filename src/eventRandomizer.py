
import pygame
import random
import animations

last_event = pygame.time.get_ticks()
last_busy = pygame.time.get_ticks()
last_walk = pygame.time.get_ticks()

walk_delay = 30000
blink_delay = 5000

blink_duration = 1000
walk_duration = 5000

current_busy_time = 0
busy = False

walk_chance = 10

def blink():
    global current_busy_time
    current_busy_time = blink_delay
    animations.startBlink()


def move():
    pass



def update():
    global last_event

    current_time = pygame.time.get_ticks()

    if busy: 
        global current_busy_time
        global last_busy

        busy_time = pygame.time.get_ticks()
        if busy_time - last_busy >= current_busy_time:
            last_busy = busy_time


    if current_time - last_event >= blink_delay + random.randint(-2000, 2000) and not busy: 
        last_event = current_time
        blink()

    

    

