from tkinter import *
import random
from tkinter import messagebox
import tkinter.font as font

root = Tk()
root.title("Number guessing game")
root.geometry("500x500")

def display_name():
    name = entry_1.get()
    messagebox.showinfo("Hello","Hello,"+name+",take a guess.")


computer_number = random.randint(1,20)

def check_number():
    player_number = int(entry_2.get())
    if computer_number>player_number:
        messagebox.showinfo("Low","Your number is to low")
    elif computer_number<player_number:
        messagebox.showinfo("High","Your number is too high")
    elif computer_number == player_number:
        messagebox.showinfo("Perfect","You guessed correctly")

label_1 = Label(root,text="Welcome to our game!",font=font.Font(size=30),fg="light green")
label_1.pack(pady=10)

frame = Frame(root)
frame.pack()

label_2 = Label(frame,text="What's your name?")
label_2.grid(column=0,row=0,padx=10,pady=10)

entry_1 = Entry(frame)
entry_1.grid(column=0,row=1,padx=10,pady=10)

btn_1 = Button(frame,text="OK",command=display_name)
btn_1.grid(column=1,row=1,pady=10,padx=10)

label_3 = Label(frame,text="Take a guess:")
label_3.grid(column=0,row=2,pady=10,padx=10)

entry_2 = Entry(frame)
entry_2.grid(column=0,row=3,pady=10,padx=10)

btn_2 = Button(frame,text="Guess",command=check_number)
btn_2.grid(column=1,row=3,pady=10,padx=10)

root.mainloop()