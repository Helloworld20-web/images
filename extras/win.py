from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import random

randomimages = ["images/Mi Hi Hi.png", "images/mi2.jpg", "images/mi3.jpg", "images/mi4.jpg", "images/mi5.jpg", "images/mi6.jpg"]

def open_new_window_and_images():
    # 1. Create the top-level window
    new_window = Toplevel(window)
    new_window.title("Random Image")
    new_window.geometry("380x280")

    # 2. Add widgets to the top-level window
    label = Label(new_window, text="Mi Mi!")
    label.pack(pady=20)

    ranimg = random.choice(randomimages)

    try:    
        img_file = Image.open(ranimg)
        img_file = img_file.resize((300, 180))
    except FileNotFoundError:
        messagebox.showerror('Error!', f'No file called {ranimg} found!')

    bro.config(text=f"Opened {ranimg}")

    photo = ImageTk.PhotoImage(img_file)

    image = Label(new_window, image=photo)
    image.image = photo
    image.pack()

    close_btn = Button(new_window, text="Close window", bg="grey", command=new_window.destroy)
    close_btn.pack()

# Create the main window
window = Tk()
window.title("Main window")
window.geometry("400x300")

# Button to trigger the top-level window
open_btn = Button(window, text="Open random image", bg="grey", command=open_new_window_and_images)
open_btn.pack(pady=50)

bro = Label(window, text="")
bro.pack(pady=50)

window.mainloop()