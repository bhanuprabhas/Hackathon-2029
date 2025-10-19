from tkinter import *
#added this line for seeing commit again


root = Tk()
root.title("My First gui")
root.geometry("400x400")

Label(root,text = "Enter your name:").grid(row=0,column=0)
Name_entry = Entry(root)
Name_entry.grid(row=0,column=1)

def greet():
    a = Name_entry.get()
    Label(root,text=f"hello {a}").grid(row=2,column=0)

Button(root,text="Click me",command=greet).grid(row=1,column=1)    
root.mainloop()