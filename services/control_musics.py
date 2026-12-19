import pygame as pg 
import time 

pg.mixer.init()

def play_music(file_path):
    pg.mixer.music.load(file_path)
    pg.mixer.music.play()

def is_busy():
    return pg.mixer.get_busy()
