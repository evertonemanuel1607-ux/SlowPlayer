from models.model import cursor,conection
from . import control_files
import random


def getmusics():
    command = cursor.execute("Select * from musics")
    musics = command.fetchall()
    if musics:
        return musics
    else:
        control_files.open_folder(control_files.read_path())

    
def addmusics(name,local):
    cursor.execute("insert into musics(nome,local) Values(?,?)",(name,local))
    conection.commit()

def addplaylist(name,local):
    cursor.execute("insert into playlists(nome,local) Values(?,?)",(name,str(local)))
    conection.commit()

def searchplay(name):
    cursor.execute("Select * from playlists where nome = ?",(name,))
    return cursor.fetchone()[2]

def searchplays():
    cursor.execute("Select * from playlists")
    return cursor.fetchall()

def searchmusic(name):
    cursor.execute("Select * from musics where nome = ?",(name,))
    return cursor.fetchone()

def searchmusic_path(path):
    cursor.execute("Select * from musics where local = ?",(path,))
    return cursor.fetchone()[1]

def randommusic(list_now):
    cursor.execute("Select COUNT(*) from musics")
    limit = cursor.fetchone()[0]
    next_music = list_now[0]
    while next_music in list_now:
        number = random.randint(1,limit)
        cursor.execute("Select * from musics where id = ?",(number,))
        next_music = cursor.fetchone()[2]

    return next_music

def destroy_playlistbank(name):
    cursor.execute("Delete from playlists where nome = ?",(name,))
    conection.commit()

def countmusic():
    cursor.execute("Select COUNT(*) from musics")
    return cursor.fetchone()[0]