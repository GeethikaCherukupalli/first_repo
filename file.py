import tkinter as tk
import tkinter.font as tfont

window = tk.Tk()
window.title("TKinter GUI")
window.minsize(width=800,height=600)
 
custom = tfont.Font(family="Times New Roman",size=20,slant='italic',weight='bold')

label = tk.Label(text="Hello World!\nHave a nice day",font=custom)
label.pack()



window.mainloop()