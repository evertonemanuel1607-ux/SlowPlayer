import pygame as pg 
import time 

music_now = ""
pause = True

pg.mixer.init()

def play_music(file_path):
    global music_now
    pg.mixer.music.load(file_path)
    pg.mixer.music.play()
    music_now = file_path

def is_busy():
    return pg.mixer_music.get_busy()

def init_music():
    pg.mixer_music.stop()

def pause_music():
    pause = False

# problema está no tocador do control_files. ele apenas analisa se o player esta ocupado ou não. Logo quando pausado, o player fará mais nada, de modo que a próxima música seja reproduzida.