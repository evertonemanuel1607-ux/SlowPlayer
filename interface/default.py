import customtkinter as ctk 
from tkinter import filedialog
import tkinter as tk

from services.control_bank import getmusics
from services import control_files
from . import menu

class Folder_select_Menu():
    def __init__(self,root):
        self.root = root
        self.frame_main = ctk.CTkFrame(root)
        self.frame_main.pack(pady=5)

        self.entry_info = ctk.CTkEntry(self.frame_main,placeholder_text="Folder of Musics...")
        self.entry_info.pack(pady=5)

        self.botao = ctk.CTkButton(self.frame_main,text="Upload Folder",command=self.get_folder)
        self.botao.pack(pady=5)

        self.botao2 = ctk.CTkButton(self.frame_main,text="Send",command=self.send_folder)
        self.botao2.pack(pady=5)

    def destroy_root(self):
        self.root.withdraw()
        control_files.open_folder()
        menu.start_windows()

        

    def get_folder(self):
        folder = filedialog.askdirectory(title="Your Folder...")
        if folder:
            self.entry_info.delete(0,tk.END)
            self.entry_info.insert(0,folder)


    def send_folder(self):
        get_entry = self.entry_info.get()
        if get_entry:
            control_files.write_path(get_entry)
            self.destroy_root()


        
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


    def destroy_yourself(self):
        self.frame_show_musics.destroy()

    def show_muscis(self):
        all_musics = getmusics()
        if all_musics:
            for a in all_musics:
                self.texto_musica = ctk.CTkLabel(self.frame_show_musics,text=f"Nome: {a[1]} Artista: {a[2]}")
                self.texto_musica.pack(pady=5)
                self.button_start = ctk.CTkButton(self.frame_show_musics,text="Start")
                self.button_start.pack(pady=5)