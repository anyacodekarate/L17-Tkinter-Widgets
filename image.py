from tkinter import *
from PIL import Image , ImageTk

root=Tk()
root.title("Plant")
root.geometry("400x400")

upload=Image.open("plant.jpeg")
image1=ImageTk.PhotoImage(upload)

label=Label(root,image=image1 , height=350 , width=300)
label.place(x=50 , y=0)

label2=Label(root , text="This is how you add image")
label2.place(x=40 , y=360)
root.mainloop()