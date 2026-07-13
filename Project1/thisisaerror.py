import tkinter as tk
from tkinter import messagebox

def open_warning_window():
    # 1. Create the top-level window
    warn_window = tk.Toplevel(root)
    warn_window.title("Alert Screen")
    warn_window.geometry("300x150")

    # 2. Force focus so user must interact with this window
    warn_window.grab_set()

    # 3. Trigger the built-in warning message box
    messagebox.showwarning(
        title="System Warning",
        message="An unauthorized change was detected!",
        parent=warn_window  # Centers the alert over the top-level window
    )

    # 4. Optional label inside the top-level window itself
    label = tk.Label(warn_window, text="Please resolve the issue above.", fg="red")
    label.pack(pady=20)

    close_btn = tk.Button(warn_window, text="Dismiss", command=warn_window.destroy)
    close_btn.pack()

# Main Application Window
root = tk.Tk()
root.title("Main Application")
root.geometry("400x300")

launch_btn = tk.Button(root, text="Trigger Warning Window", command=open_warning_window)
launch_btn.pack(pady=100)

root.mainloop()