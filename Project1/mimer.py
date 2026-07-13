from tkinter import *
from PIL import Image, ImageTk

window = Tk()
window.title("Mi")
window.geometry("400x300")

mi_image = Image.open("Mi Hi Hi.png")
mi_image = mi_image.resize((120, 120))
mip = ImageTk.PhotoImage(mi_image)
picture = Label(window, image=mip)
picture.pack()

window.mainloop()