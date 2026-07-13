import tkinter as tk

def open_new_window():
    # 1. Create the top-level window
    new_window = tk.Toplevel(root)
    new_window.title("Secondary Window")
    new_window.geometry("300x200")

    # 2. Add widgets to the top-level window
    label = tk.Label(new_window, text="This is a Toplevel Window!")
    label.pack(pady=20)

    close_btn = tk.Button(new_window, text="Close Window", command=new_window.destroy)
    close_btn.pack()

# Create the main window
root = tk.Tk()
root.title("Main Window")
root.geometry("400x300")

# Button to trigger the top-level window
open_btn = tk.Button(root, text="Open Toplevel Window", command=open_new_window)
open_btn.pack(pady=50)

root.mainloop()
