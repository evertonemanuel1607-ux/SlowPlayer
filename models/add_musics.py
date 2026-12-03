from . import model

def add_musics(name,local):
    model.cursor.execute("insert into musics(nome,local) Values(?,?)",(name,local,))
    model.conection.commit()