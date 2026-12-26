import pygame as pg 
import time 

pg.mixer.init()

def play_music(file_path):
    pg.mixer.music.load(file_path)
    pg.mixer.music.play()
    print(pg.mixer.music.get_busy())

def is_busy():
    return pg.mixer_music.get_busy()

def init_music():
    pg.mixer_music.stop()

