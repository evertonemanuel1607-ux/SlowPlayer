import customtkinter as ctk 
from services.first import getmusics

class Menu_Main():
    def __init__(self,root):
        self.frame_menu = ctk.CTkFrame(root,height=50,width=1900)
        self.frame_menu.place(y=0,x=0)

        self.button_musics = ctk.CTkButton(self.frame_menu,text="Musics")
        self.button_musics.place(x=10)

        self.button_play = ctk.CTkButton(self.frame_menu,text="Playlists")
        self.button_play.place(x=180)

        self.button_config = ctk.CTkButton(self.frame_menu,text="Settings")
        self.button_config.place(x=350)

    def destroy_yourself(self):
        self.frame_menu.destroy()

class Menu_Musics():
    def __init__(self,root):
        self.frame_show_musics = ctk.CTkFrame(root,height=50, width=800)
        self.frame_show_musics.pack(pady=50)

        all_musics = getmusics()
        for a in all_musics:
            self.texto_musica = ctk.CTkLabel(self.frame_show_musics,text=f"Nome: {a[1]} Artista: {a[2]}")
            self.texto_musica.pack(pady=5)
            self.button_start = ctk.CTkButton(self.frame_show_musics,text="Start")
            self.button_start.pack(pady=5)

    def destroy_yourself(self):
        self.frame_show_musics.destroy()