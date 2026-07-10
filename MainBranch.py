from tkinter import *
import tkinter as tk
from Defines import main_label; 
#Root
root = tk.Tk()
root.title("Alpha's Paint Tool")
root.geometry ("640x480")
root.resizable(width=False, height=False)
main_label(root)
#painting stuff

def draw(event):
    x1, y1, x2, y2 = (event.x - 5), (event.y - 5), (event.x + 5), (event.y + 5)
    color = "black"
    paint.create_oval(x1, y1, x2, y2, fill = color)

paint = Canvas(root, width=700, height=500,)

paint.bind("<B1-Motion>", draw)

paint.pack()
#mainloop
root.mainloop()
