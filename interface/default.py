import customtkinter as ctk 
from tkinter import filedialog
import tkinter as tk
import threading
import time

from services import control_files,control_bank,control_musics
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

        self.texto_beta = ctk.CTkLabel(root,text="Bom dia, Caro testador! A primeira versão do Slowplayer encontra-se em uma versão primitiva do deseing\nMas isso não implica diretamente na lógica! Além dos milhares de erros que encontrei! Encontrem os seus próprios!")
        self.texto_beta.pack(pady=5)

    def destroy_root(self):
        self.root.withdraw()
        control_files.open_folder(control_files.read_path())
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
    def __init__(self,root,frame_m,frame_p,frame_s):
        self.playlist = frame_p 
        self.music = frame_m
        self.settings = frame_s
        # Menu exibida em todas e responsável pela coordenação das janelas
        self.frame_menu = ctk.CTkFrame(root,height=50,width=1900)
        self.frame_menu.place(y=0,x=0)

        self.button_musics = ctk.CTkButton(self.frame_menu,text="Musics",command=self.open_frame_music)
        self.button_musics.place(x=10)

        self.button_play = ctk.CTkButton(self.frame_menu,text="Playlists",command=self.open_frame_play)
        self.button_play.place(x=180)

        self.button_config = ctk.CTkButton(self.frame_menu,text="Settings",command=self.open_frame_settings)
        self.button_config.place(x=350)

        

    def open_frame_play(self):
        self.music.forget_yourself()
        self.settings.forget_yourself()
        self.playlist.frame.pack(pady=50)
        self.playlist.frame_entry.pack_forget()
        self.playlist.forget_menu()
        

    def open_frame_music(self):
            self.playlist.forget_yourself()
            self.settings.forget_yourself()
            self.music.frame_show_musics.pack(pady=50)
            self.playlist.forget_menu()

    def open_frame_settings(self):
        self.music.forget_yourself()
        self.playlist.forget_yourself()
       

        self.settings.frame.pack(pady=5)

   

            

class Menu_Musics():
    def __init__(self,root):
        self.menu:Control_Music_Menu = Control_Music_Menu(root)

        self.frame_show_musics = ctk.CTkFrame(root,height=50, width=800)
        self.frame_show_musics.pack(pady=50)

       
    def forget_yourself(self):
        self.frame_show_musics.pack_forget()


    def show_muscis(self):
        all_musics = control_bank.getmusics()
        if all_musics:
            for a in all_musics:
                print(a[2])
                self.texto_musica = ctk.CTkLabel(self.frame_show_musics,text=f"{a[1]}")
                self.texto_musica.pack(pady=5)

                self.button_start = ctk.CTkButton(self.frame_show_musics,text=f"Start{a[0]}",command= lambda b = a : threading.Thread(target=self.play_music_,args=(b,)).start())
                self.button_start.pack(pady=5)

    def play_music_(self,local):
       control_files.random_music(local[2])
       
      

 


class Playlist_Menu():
    def __init__(self,root):
        self.root = root
        self.menu = None
        # esta classe vai criar um objeto???      
        self.frame = ctk.CTkFrame(root,height=50,width=1900)
        self.frame.pack(pady=6)

        self.button = ctk.CTkButton(self.frame,text="Create Playlist...",command=self.frame_entry)
        self.button.pack(pady=5)

        self.frame_entry = ctk.CTkFrame(root,height=50,width=1900)
        self.camp1 = ctk.CTkEntry(self.frame_entry,placeholder_text="Name...")
        self.button_get = ctk.CTkButton(self.frame_entry,text="Send",command=self.new_playlist)

        self.show_play()
        # Dentro da cada Playlist terá um botão para ver as músicas e dentro terá a opção de add música a playlists

    def show_play(self):
        playlists = control_bank.searchplays()
        if playlists:
            for p in playlists:
                self.play = ctk.CTkLabel(self.frame,text=f"{p[1]}")
                self.play.pack(pady=10)

                self.play_bnt = ctk.CTkButton(self.frame,text='View',command= lambda a = p[1]:self.open_frame(a))
                self.play_bnt.pack(pady=5)

                self.play_bnt2 = ctk.CTkButton(self.frame,text='Remove',command= lambda a = p[1]: self.destroy_playlist(a))
                self.play_bnt2.pack(pady=5)

    def frame_entry(self):
        self.frame.pack_forget()

        self.frame_entry.pack(pady=50)
        self.camp1.pack(pady=5)
        self.button_get.pack(pady=5)
    
    def destroy_playlist(self,name):
        control_files.destroy_playlist(name)
        self.play_bnt2.pack_forget()
        self.play_bnt.pack_forget()
        self.play.pack_forget()

    def forget_yourself(self):
        self.frame.pack_forget()
        self.frame_entry.forget()

    def new_playlist(self):
        name = self.camp1.get()
        result = control_files.create_playlist(name)
        if result:
            self.play = ctk.CTkLabel(self.frame,text=name)
            self.play.pack(pady=5)

            self.play_bnt = ctk.CTkButton(self.frame,text='View',command= lambda a = name:self.open_frame(a))
            self.play_bnt.pack(pady=5)

            self.play_bnt2 = ctk.CTkButton(self.frame,text='Remove',command= lambda a = name: self.destroy_playlist(a))
            self.play_bnt2.pack(pady=5)

            self.frame_entry.forget()
            self.frame.pack(pady=50)

    def open_frame(self,name):
        self.menu = Musics_in_playlist(self.root,name)
        self.frame.pack_forget()

    def forget_menu(self):
        if self.menu:
            self.menu.forget_yourself()

class Musics_in_playlist():
    def __init__(self,root,playlist):
        self.playlist = playlist 
        self.lista = control_files.read_playlist(self.playlist)

        self.frame = ctk.CTkFrame(root,width=1900, height=50)
        self.frame.pack(pady=5)

        self.text_play = ctk.CTkLabel(self.frame,text=f"{playlist}")
        self.text_play.pack(pady=5)

        self.button_add = ctk.CTkButton(self.frame,text="Add Music",command=self.show_frame2)
        self.button_add.pack(pady=5)

        self.button_play = ctk.CTkButton(self.frame,text="Play!",command=lambda: threading.Thread(target=self.music_in_sequence).start())
        self.button_play.pack(pady=5)

        self.frame2 = ctk.CTkFrame(root,height=50,width=1900)
        self.selection = tk.Listbox(self.frame2)
        self.button_send = ctk.CTkButton(self.frame2,text="Send",command=self.add_musics_play)

        self.musics_show()

    def forget_yourself(self):
        self.frame.forget()
        

    def add_musics(self):
        musics_now = control_bank.getmusics()
        for m in musics_now:
            self.selection.insert(tk.END,m[1])

    def remove_musics(self):
        for i in range(control_bank.countmusic()):
            self.selection.delete(0,tk.END)

    def show_frame2(self):
        self.add_musics()
        self.frame.pack_forget()

        self.frame2.pack(pady=50)
        self.selection.pack(pady=50)
        self.button_send.pack(pady=50)

    def add_musics_play(self):
        selection = self.selection.get(self.selection.curselection()) # selecao de apenas um
        if selection:    
            control_files.write_playlist(self.playlist,selection)
            self.lista.append(selection)
        elif selection and len(selection) > 1:
            for s in selection:
                control_files.write_playlist(self.playlist,s)
        self.remove_musics()
        self.frame2.forget()
        self.frame.pack(pady=50)
        print("Tudo Certo!")
    def musics_show(self):
        if self.lista:
            for i in self.lista:
                
                label_title = ctk.CTkLabel(self.frame,text=f"{i[1]}")
                label_title.pack(pady=5)

                bnt_play = ctk.CTkButton(self.frame,text="Play!",command= lambda a = i[1] :threading.Thread(target=self.music_in_sequence2 ,args=(a,)).start()) 
                bnt_play.pack(pady=5)

    def music_in_sequence(self):
        control_files.musics_in_order(self.playlist)

    def music_in_sequence2(self,name):
        control_files.musics_in_order_solo(self.playlist,name)
      
class Setings_Menu():
    def __init__(self,root):
        self.frame = ctk.CTkFrame(root,width=1200,height=1200)
        self.frame.pack(pady=50)

        self.entry1 = ctk.CTkEntry(self.frame,placeholder_text="Change folder...")
        self.entry1.pack(pady=50)

        self.button1 = ctk.CTkButton(self.frame,text="Upload",command=self.send_entry)
        self.button1.pack(pady=5)

        self.button2 = ctk.CTkButton(self.frame,text="Send!",command=self.send_newfolder)
        self.button2.pack(pady=5)

        self.label_secret = ctk.CTkLabel(self.frame,text="Por favor reiniciar o programa após mudança da pasta padrão!")

    def forget_yourself(self):
        self.frame.pack_forget()

    def send_entry(self):
        folder = filedialog.askdirectory(title="New Folder...")
        if folder:
            self.entry1.delete(0,tk.END)
            self.entry1.insert(0,folder)
    def send_newfolder(self):
        new_path = self.entry1.get()
        control_files.new_file(new_path)
        self.entry1.delete(0,tk.END)
        self.label_secret.pack(pady=5)


class Control_Music_Menu():
    def __init__(self,root):
        self.first = False 

        self.frame_music_now = ctk.CTkFrame(root,height=50,width=500)
        self.frame_music_now.place(x=0,y=885)

        self.label_name_music = ctk.CTkLabel(self.frame_music_now,text="")
        self.label_name_music.pack(pady=5)
        

        self.botao_next = ctk.CTkButton(self.frame_music_now,text="Next!",command=self.next_music)
        self.botao_next.pack(pady=5)       

        self.botao_pause = ctk.CTkButton(self.frame_music_now,text="Pause!",command=self.real_pause)
        self.botao_pause.pack(pady=5)
        
        threading.Thread(target=self.i_alive).start()
        

    def forget_yourself(self):
        self.frame_music_now.place_forget()

    def next_music(self):
        control_files.restart()

    def real_pause(self):
        control_musics.pause = False
        
    def i_alive(self):
        while True:
            if control_musics.music_now != '' and control_musics.is_busy:
                music_name_mow = control_bank.searchmusic_path(control_musics.music_now)
                self.label_name_music.configure(text=music_name_mow)
                if not self.first:
                    self.open_animation()
                    self.first = True
            
            time.sleep(7)

    def open_animation(self):
        y_ = 885
        for i in range(40):
            y_ -= 5
            self.frame_music_now.place(y= y_)
            time.sleep(0.02)
            
                

    
        