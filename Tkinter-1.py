from tkinter import *

window = Tk()
window.title('A Simple GUI')
window.geometry('400x300')

greeting = Label(window, text="Hello, user", fg='blue', bg='white')
button = Button(text="Click Me", bg='black', fg='white')
entry = Entry(fg="yellow", bg="black", width=50)

greeting.pack()
button.pack()
entry.pack()

frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()
label = Label(master=frame, text="This is a label in a frame")
label.pack()

textbox = Text(fg='green', bg='yellow')
textbox.pack()

window.mainloop()