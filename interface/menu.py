import customtkinter as ctk 
from services.first import getmusics

root = ctk.CTk()
root.geometry("500x500")
root.title("SlowPlayer")

# Menu 

frame_menu = ctk.CTkFrame(root,height=50,width=1900)
frame_menu.place(y=0,x=0)

button_musics = ctk.CTkButton(frame_menu,text="Musics")
button_musics.place(x=10)

button_play = ctk.CTkButton(frame_menu,text="Playlists")
button_play.place(x=180)

# Exibição

all_musics = getmusics()
for a in all_musics:
    texto_musica = ctk.CTkLabel(root,text=f"Nome: {a[1]} Artista: {a[2]}")
    texto_musica.pack(pady=5)

def start_windows():
    root.mainloop()