import customtkinter as ctk 
from . import default

root = ctk.CTk()
root.geometry("500x500")
root.title("SlowPlayer")


menu_music = default.Menu_Musics(root)

menu_play = default.Playlist_Menu(root)
menu_play.forget_yourself()

menu = default.Menu_Main(root,menu_music, menu_play)






def start_windows():
    menu_music.show_muscis()
    root.mainloop()