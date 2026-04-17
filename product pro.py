from tkinter import *

root = Tk()
root.title('Getting started with widgets')
root.geometry('400x300')

app_brief_lbl = Label(text='Hey there! Put two numbers that will be multiplied.', fg="white", bg="#111111", height=1, width=300)

num_1_lbl = Label(text="First:", bg= "#D413D4")
num_2_lbl = Label(text="Second:", bg= "#D413D4")
num_1 = Entry()
num_2 = Entry()


def display():
    try: 
        n1 = float(num_1.get())
        n2 = float(num_2.get())

        result = n1*n2
    
        greet = "The result of the two numbers is "+str(result)+"!"

        text_box.insert(END, greet)
    except ValueError:
        text_box.insert("Enter a number.")


text_box = Text(height=3)

btn = Button(text='Multiply', height=1, bg="#0F33E8", fg="white", command = display)

app_brief_lbl.pack()
num_1_lbl.pack()
num_1.pack()
num_2_lbl.pack()
num_2.pack()
btn.pack()
text_box.pack()

root.mainloop()