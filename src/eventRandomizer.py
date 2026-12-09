import eventRandomizer
import data
import main



def firstEvent():
    blink()


def blink():
    for sprite in data.sprite_blink:
        data.current_sprite = sprite
        