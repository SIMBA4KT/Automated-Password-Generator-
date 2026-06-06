# A simple Password Generator Program

from tkinter import *
from tkinter.font import Font
from tkinter import filedialog


def generate():
    pass


def save_password():
    pass


root = Tk()
root.title("Password generator")

screenWidth = root.winfo_screenwidth()
screenHeight = root.winfo_screenheight()

rootWidth = 500
rootHeight = 500
x = int((screenWidth/2) - (rootWidth/2))
y = int((screenHeight/2)-(rootHeight/2))

root.geometry("{}x{}+{}+{}".format(rootWidth, rootHeight, x, y))


# title_label = Label(root, text="Generate or Create your own password!",
# fg = "#000000", bg = "#172A3A").grid(row=0, column=1, columnspan=3)

username_label = Label(root, text="Username: ").grid(
    row=0, column=0, columnspan=1)
username_entry = Entry(root).grid(row=0, column=1, columnspan=3)

password_label = Label(root, text="Password").grid(row=1, column=0)
password_entry = Entry(root).grid(row=1, column=1, columnspan=3)

generate_button = Button(root, text="Generate", command=generate).grid(
    row=3, column=2, columnspan=2)
save_button = Button(root, text="Save", command=save_password).grid(
    row=3, column=4, columnspan=3)

root.mainloop()
