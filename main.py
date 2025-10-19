import tkinter as tk
from tkinterdnd2 import *

def on_drop(event):
    dropped_file = event.data
    drop_zone.config(text=f'Dropped file:\n{dropped_file}')

root = TkinterDnD.Tk()
root.geometry("400x300")
root.title("MetaWeaver")

menu = tk.Menu(root)
root.config(menu=menu)
filemenu = tk.Menu(menu, tearoff=0)
filemenu.add_command(label="Open ..")
filemenu.add_command(label="Save ..")
filemenu.add_separator()
filemenu.add_command(label="Exit", command=root.quit)
menu.add_cascade(label="File", menu=filemenu)
helpmenu = tk.Menu(menu, tearoff=0)
helpmenu.add_command(label="Documentation")
helpmenu.add_command(label="About ..")
menu.add_cascade(label="Help", menu=helpmenu)

w = tk.Label(root, text='MetaWeaver', font=('Arial', 24))
w.pack()

drop_zone = tk.Label(root, text="Drag an drop a file here", relief="groove", width=45, height=2)
drop_zone.pack(pady=20)
drop_zone.drop_target_register(DND_FILES)
drop_zone.dnd_bind('<<Drop>>', on_drop)

#Button
def extractor():
    new_window = tk.Toplevel(root)
    new_window.title("New Window")
    new_window.geometry("300x200")
    tk.Label(new_window, text="This is a new window").pack(pady=20)

def injector():
    new_window = tk.Toplevel(root)
    new_window.title("New Window")
    new_window.geometry("300x200")
    tk.Label(new_window, text="This is a new window").pack(pady=20)


button = tk.Button(root, text="Extract Meta Data", command=extractor)
button.pack(pady=10)

button = tk.Button(root, text="Inject Script", command=injector)
button.pack(pady=10)

root.mainloop()