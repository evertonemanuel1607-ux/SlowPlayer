import sqlite3 

conection = sqlite3.connect("musics.db")
cursor = conection.cursor()

cursor.execute("""
    create table if not exists musics (
        id integer primary key autoincrement,
        nome varchar(50) not null,
        artista varchar(50) not null,
        local varchar(200) not null

        );



""")

cursor.execute("""
        create table if not exists playlists (
            id integer primary key autoincrement,
            nome varchar(60) not null,
            local TEXT not null
        
            
            
            );



""")

conection.execute("insert into musics(nome,artista,local) Values(?,?,?)",("Novo Som","Novo Som","confia"))


