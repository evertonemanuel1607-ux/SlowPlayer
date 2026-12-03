import customtkinter as ctk 
from . import default

root = ctk.CTk()
root.geometry("500x500")
root.title("SlowPlayer")

# Menu 

menu = default.Menu_Main(root)

# Exibição

menu_music = default.Menu_Musics(root)


def start_windows():
    menu_music.show_muscis()
    root.mainloop()