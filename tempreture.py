from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from tkinter import filedialog
from tkinter import font
from tkinter import Tk,Label
import tkinter.font as font

a=1000
scr=Tk()
scr.geometry("800x700")
scr.config(background="Tan",bd=10,borderwidth=10,relief="ridge")

afont=font.Font(family="Impact",size=25,weight="normal",slant="italic")
label=Label(scr,text="Temperature Calcualator",background="Tan",font=afont)
label.pack()

Label(scr,text="What unit would you like to convert from",background="Tan",border=10,borderwidth=5,relief="flat")
Label(scr,text="What unit would you like to convert to",background="Tan",border=10,borderwidth=5,relief="flat")

Label(scr,text="Enter your accuired tempereture",background="Tan",border=10,borderwidth=5,relief="ridge").pack(side="top",anchor="nw",padx=100,pady=50)
T=Entry(scr,width=20,font="Ariel 20 bold",justify="center",takefocus=TRUE).place(x=a/3,y=a//10)

b=Button(scr,text="CONVERT").place(x=a/4,y=a/5)


scr.mainloop()

