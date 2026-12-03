from interface.menu import start_windows 
from interface.initial import start_windows_i
from services import control_files

value = control_files.exists_file()

if value:
    start_windows()
if not value:
    control_files.create_path()
    start_windows_i()