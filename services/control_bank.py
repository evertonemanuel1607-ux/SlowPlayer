from models.model import cursor,conection

def getmusics():
    command = cursor.execute("Select * from musics")
    musics = command.fetchall()
    if musics:
        return musics
    
def addmusics(name,auth,local):
    cursor.execute("insert into musics(nome,artista,local) Values(?,?,?)",(name,auth,local))
    conection.commit()
    
