from tkinter import*
import tkinter.font as font
from tkinter import messagebox

root = Tk()
root.title("Speed Calculator")
root.geometry("300x300")

label_1 = Label(root,text="Calculate your speed",font=font.Font(size=20),fg="light green")
label_1.pack()

frame = Frame(root)
frame.pack()

label_2 = Label(frame,text="The distance you traveled:")
label_2.grid(column=0,row=0,pady=10)

entry_1 = Entry(frame)
entry_1.grid(column=1,row=0,pady=10)

label_3 = Label(frame,text="The time you took:")
label_3.grid(column=0,row=1,pady=10)

entry_2 = Entry(frame)
entry_2.grid(column=1,row=1,pady=10)

btn_1 = Button(frame,text="Calculate",bg="green",fg="white")
btn_1.grid(column=0,row=4,pady=10)

root.mainloop()