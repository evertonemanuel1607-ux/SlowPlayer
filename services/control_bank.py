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

def randommusic(old_music):
    cursor.execute("Select COUNT(*) from musics")
    limit = cursor.fetchone[0]
    number = random.randint(1,limit)
    while number == old_music[0]:
        number = random.randint(1,limit)

    cursor.execute("Select * from musics where id = ?",(number,))
    return cursor.fetchone()[2]