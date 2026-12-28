import customtkinter as ctk 
from . import default

root = ctk.CTk()
root.title("SlowPlayer")
root.geometry("500x500")

menu_1 = default.Folder_select_Menu(root)

def start_windows_i():
    root.mainloop()

