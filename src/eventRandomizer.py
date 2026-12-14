import pygame
import random
import animations
import windowUpdate

last_blink = pygame.time.get_ticks()
last_busy = pygame.time.get_ticks()
last_walk = pygame.time.get_ticks()
last_move_step = pygame.time.get_ticks()

walk_delay = 30000
blink_delay = 5000

blink_duration = 1000
walk_duration = 5000

current_busy_time = 0
busy = False

walk_chance = 10

next_blink_delay = blink_delay + random.randint(-2000, 2000)
next_walk_delay = walk_delay + random.randint(-5000, 2000)

move_direction = 0
move_steps = 0


def blink(current_time):
    global busy
    global current_busy_time
    global last_busy
    global next_blink_delay

    current_busy_time = blink_duration
    busy = True
    last_busy = current_time
    next_blink_delay = blink_delay + random.randint(-2000, 2000)

    animations.startBlink()


def move(which, current_time):
    global busy
    global current_busy_time
    global last_busy
    global last_move_step
    global move_direction
    global move_steps
    global next_walk_delay

    current_busy_time = walk_duration
    busy = True
    last_busy = current_time
    last_move_step = current_time

    move_direction = which
    move_steps = 0

    next_walk_delay = walk_delay + random.randint(-5000, 2000)


def update():
    global last_blink
    global last_walk
    global busy
    global last_move_step
    global move_steps
    global move_direction

    current_time = pygame.time.get_ticks()

    if busy:

        if move_direction != 0:
            while current_time - last_move_step >= walk_duration / 100 and move_steps < 100:

                last_move_step += walk_duration / 100

                if move_direction == 1:
                    windowUpdate.UpdateWindow(-1, 0)
                if move_direction == 2:
                    windowUpdate.UpdateWindow(1, 0)
                if move_direction == 3:
                    windowUpdate.UpdateWindow(0, -1)
                if move_direction == 4:
                    windowUpdate.UpdateWindow(0, 1)

                move_steps += 1

        if current_time - last_busy >= current_busy_time:
            busy = False
            move_direction = 0  


    if current_time - last_blink >= next_blink_delay and not busy:
        last_blink = current_time
        blink(current_time)


    if current_time - last_walk >= next_walk_delay and not busy:
        last_walk = current_time
        move(random.randint(1, 4), current_time)