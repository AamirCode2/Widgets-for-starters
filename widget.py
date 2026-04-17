from tkinter import *
from datetime import date

root = Tk()
root.title('Getting started with widgets')
root.geometry('400x300')

lbl = Label(text='Hey there!', fg="white", bg="#E98B07", height=1, width=300)

name_lbl = Label(text="Full name", bg= "#D413D4")
name_entry = Entry()

def display():
    name = name_entry.get()

    global message
    message = "Welcome to the application! \nToday's date is: "
    greet = "hello "+name+"\n"

    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box = Text(height=3)

btn = Button(text='Begin', command=display, height=1, bg="#0F33E8", fg="white")

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

# Start the GUI event loop
root.mainloop()