import pygame
import data



def UpdateWindow(changeX, changeY):
    global windowX, windowY
    data.windowX += changeX
    data.windowY += changeY

    data.window.position = (data.windowX, data.windowY)
