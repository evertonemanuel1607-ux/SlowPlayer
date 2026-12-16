from models.model import cursor,conection
from . import control_files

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
    cursor.execute("Select * from music where nome = ?",(name,))
    return cursor.fetchone()

    