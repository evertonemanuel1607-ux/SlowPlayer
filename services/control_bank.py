from models.model import cursor

def getmusics():
    command = cursor.execute("Select * from musics")
    musics = command.fetchall()
    if musics:
        return musics
    

