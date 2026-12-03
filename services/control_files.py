from pathlib import Path
from models import add_musics

def read_path():
    path_file = Path().absolute() / 'infos' / 'local.txt'
    return path_file.read_text()

def create_path():
    path_folder = Path().absolute() / 'infos'
    path_folder.mkdir()

    path_file = path_folder / 'local.txt'
    path_file.touch()
    return "Arquivo Criado!"

def write_path(local):
    path_file = Path().absolute() / 'infos' / 'local.txt'
    with open(path_file,'w') :
        path_file.write_text(local)

def exists_file():
    path_file = Path().absolute() / 'infos' / 'local.txt'
    return path_file.exists()

def open_folder():
    local:Path = Path(read_path())
    for itens in local.iterdir():
        if Path(itens).suffix == ".mp3":
            add_musics(Path(itens).name,Path(itens)) # este "modulo" não está sendo chamada corretamente ocasionando em um erro severo..
