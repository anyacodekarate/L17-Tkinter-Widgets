from tkinter import *

root=Tk()
root.geometry("400x400")
root.title("ROOT")

def topwin():
    top=Toplevel()
    top.geometry("330x330")
    top.title("TOP")
    l1=Label(top , text="THIS IS HTE TOP LEVEL WINDOW")
    l1.pack()
    topwin.mainloop()

l2=Label(root,text="This is the root level")
button=Button(root, text="CLICK HERE TO SEE TOP LEVEL WINDOW" ,command=topwin)

l2.pack()
button.pack()

root.mainloop()