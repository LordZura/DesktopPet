
import pygame
import random
import animations
import windowUpdate

last_blink = pygame.time.get_ticks()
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
    global busy
    global current_busy_time
    current_busy_time = blink_delay
    busy = True
    animations.startBlink()


def move(which):
    global busy
    global current_busy_time
    current_busy_time = walk_duration
    busy = True
    for i in range(100):
            windowUpdate.UpdateWindow(-1, 0)
            
    #if (which == 1):
    #    for i in range(100):
    #        windowUpdate.UpdateWindow(-2, 0)
    #if (which == 2):
    #
    #if (which == 3):
    #
    #if (which == 4):




def update():
    global last_blink
    global last_walk
    global busy

    current_time = pygame.time.get_ticks()

    if busy: 
        global current_busy_time
        global last_busy

        if current_time - last_busy >= current_busy_time:
            last_busy = current_time
            busy = False


    if current_time - last_blink >= blink_delay + random.randint(-2000, 2000) and not busy: 
        last_blink = current_time
        blink()

    if current_time - last_walk >= walk_delay + random.randint(-5000, 2000) and not busy:
        last_walk = current_time
        move(random.randint(1, 4))

    

    

