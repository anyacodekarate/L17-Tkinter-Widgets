from tkinter import *
from tkinter import messagebox

root=Tk()
root.geometry("400x400")
root.title("ALERTTTT")

def msg():
    messagebox.showerror("alert","SCANNED A VIRUSSS !!!")

button=Button(root, text="CLICK TO SCAN VIRUS!!!", command=msg)
button.pack()

root.mainloop()