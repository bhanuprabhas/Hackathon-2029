# import tkinter as tk

# root = tk.Tk()
# root.title("Color Picker")
# root.geometry("300x200")

# def change_color(event):
#     selected = color_var.get()
#     label.config(bg=selected)

# color_var = tk.StringVar(value="white")

# label = tk.Label(root, text="Change My Color!", width=25, height=3)
# label.pack(pady=20)

# colors = ["red", "green", "blue", "yellow", "pink", "cyan"]
# menu = tk.OptionMenu(root, color_var, *colors, command=lambda _: change_color(None))
# menu.pack()

# root.mainloop()



from tkinter import *

root = Tk()
root.title("Simple Form")

Label(root, text="Name:").pack()
Entry(root).pack()

Label(root, text="Email:").pack()
Entry(root).pack()

Button(root, text="Submit").pack()

root.mainloop()