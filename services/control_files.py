from pathlib import Path
from . import control_bank, control_musics
from models import model
import threading
import time

def read_path():
    path_file = Path().home() / '.Slowplayer' / 'local.txt'
    return path_file.read_text()

def create_path():
    path_folder = Path().home() / '.Slowplayer'
    path_folder.mkdir()


    path_folder2 = path_folder / 'playlists'
    path_folder2.mkdir()

    path_file = path_folder / 'local.txt'
    path_file.touch()
    return "Arquivo Criado!"

def write_path(local):
    path_file = Path().home() / '.Slowplayer' / 'local.txt'
    with open(path_file,'w',encoding="utf-8"):
        path_file.write_text(local)

def exists_file():
    path_file = Path().home() / '.Slowplayer' / 'local.txt'
    return path_file.exists()

def open_folder(path):
    local = Path(path)
    for itens in local.iterdir():
        if Path(itens).suffix == ".mp3":
            print("Arquivos encontrados!")
            control_bank.addmusics(Path(itens).name,str(Path(itens))) 

def new_file(new_path):
    path_file = Path().home() / '.Slowplayer' / 'local.txt'
    path_file.unlink()
  
    write_path(new_path)

def create_playlist(name):
    path_file = Path().home() / '.Slowplayer' / 'playlists' / f'{name}.txt'
    path_file.touch()

    control_bank.addplaylist(name,path_file)
    return True

def read_playlist(name):
    lista_music = []
    playlist_local = control_bank.searchplay(name)
    with open(playlist_local,"r",encoding='utf-8') as file:
        for l in file.readlines():
            lista_music.append(control_bank.searchmusic(l.strip()))
    return lista_music

def write_playlist(name,name_music):
    playlist_local = control_bank.searchplay(name)
    with open(playlist_local,'a+',encoding='utf-8') as file:
        file.write(name_music  + '\n')


def getnames(tuplee):
    list_names = []
    for i in tuplee:
        list_names.append(i[1])
    return list_names

def musics_in_order(play):
    lista_musics = getnames(read_playlist(play))
    music = control_bank.searchmusic(lista_musics[0])
    control_musics.play_music(music[2])
    num = 1
    while True:
        if control_musics.is_busy():
            pass 
        else:
            control_musics.play_music(control_bank.searchmusic(lista_musics[num])[2]) 
            num += 1
        if num == len(lista_musics):
                num = 0
        time.sleep(7.0)

def musics_in_order_solo(play,name):
    print(name)
    lista_musics = getnames(read_playlist(play))
    indice = lista_musics.index(name) 
    music = control_bank.searchmusic(lista_musics[indice])
    control_musics.play_music(music[2])
    num = indice 
    while True:
        if control_musics.is_busy():
            pass 
        else:
            control_musics.play_music(control_bank.searchmusic(lista_musics[num])[2]) 
            num += 1
        if num == len(lista_musics):
                num = 0
        time.sleep(7.0)

def random_music(local):
    musics_listened = []
    music = control_musics.play_music(local)
    musics_listened.append(music)
    while True:
        if control_musics.is_busy():
            pass
        else:
            local = control_bank.randommusic(musics_listened)
            musics_listened.append(local)
            control_musics.play_music(local)
        time.sleep(7.0)


def destroy_playlist(name):
    path_play = Path(control_bank.searchplay(name))
    control_bank.destroy_playlistbank(name)

    path_play.unlink()
    

def restart():
    control_musics.init_music()



# https://www.geeksforgeeks.org/python/scrollable-frames-in-tkinter/   


    
    

