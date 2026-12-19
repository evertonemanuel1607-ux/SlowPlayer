from pathlib import Path
from . import control_bank, control_musics
import time

def read_path():
    path_file = Path().absolute() / 'infos' / 'local.txt'
    return path_file.read_text()

def create_path():
    path_folder = Path().absolute() / 'infos'
    path_folder.mkdir()

    path_folder2 = path_folder / 'playlists'
    path_folder2.mkdir()

    path_file = path_folder / 'local.txt'
    path_file.touch()
    return "Arquivo Criado!"

def write_path(local):
    path_file = Path().absolute() / 'infos' / 'local.txt'
    with open(path_file,'w',encoding="utf-8"):
        path_file.write_text(local)

def exists_file():
    path_file = Path().absolute() / 'infos' / 'local.txt'
    return path_file.exists()

def open_folder(path):
    local = Path(path)
    for itens in local.iterdir():
        if Path(itens).suffix == ".mp3":
            print("Arquivos encontrados!")
            control_bank.addmusics(Path(itens).name,str(Path(itens))) 

def create_playlist(name):
    path_file = Path().absolute() / 'infos' / 'playlists' / f'{name}.txt'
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
      
def musics_not_in_play(item):
    music = item[2]
    control_musics.play_music(music)
    musics_not_in_play(control_bank.randommusic())




   
# O primeiro item selecionado irá tocar... Em seguida começará uma geração de música aleatoria.


    
    

