from tkinter import *
from tkinter.messagebox import showinfo
from tkinter.filedialog import askopenfilename, asksaveasfilename
import os

def Newfile():
    global file
    root.title("Untitled - Notepad")
    file = None
    TextArea.delete(1.0, END)

def open():
    global file
    file = askopenfilename(defaultextension=".txt", filetypes=[("All Files", "*.*"), ("Text Documents"), ("*.txt")])
    if file == "":
        file = None
    else:
        # root.title(os.path.basename(file) + " - Notepad")
        # TextArea.delete(1.0, END)
        # f = open(file, "r")
        # TextArea.insert(1.0, f.read())
        # f.close()
        pass

def save():
    global file
    if file == NONE:
        file = asksaveasfilename(initialfile='Untitled.txt', defaultextension=".txt", filetypes=[("All Files", "*.*"), ("Text Documents"), ("*.txt")])
        if file == "":
            file = None
        else:
            # save as a new file
            # f = open(file, "w")
            # f.write(TextArea.get(1.0, END))
            # f.close()
            pass

            root.title(os.path.basename(file) + " - Notepad")
    else:
        # save the file
        # f = open(file, "w")
        # f.write(TextArea.get(1.0, END))
        # f.close()
        pass
        
def quitApp():
    root.destroy()

def cut():
    TextArea.event_generate(("<<Cut>>"))

def copy():
    TextArea.event_generate(("<<Copy>>"))

def paste():
    TextArea.event_generate(("<<Paste>>"))

def about():
    showinfo("Notepad", "This Notepad is created by Vicky on 14-04-2025")

if __name__ == '__main__':
    #Basic Tkinter setup
    root = Tk()
    root.title("Notepad")
    root.geometry("500x456")

    #adding Text area

    TextArea = Text(root, font="Lucida 13")
    file = None
    TextArea.pack(expand=True, fill=BOTH)

    # create a menubar
    Menubar = Menu(root)
    Filemenu = Menu(Menubar, tearoff=0)
    Filemenu.add_command(label="New", command=Newfile)

    #to open existing file
    Filemenu.add_command(label="Open", command=open)

    #To save the current file
    Filemenu.add_command(label="Save", command=save)
    Filemenu.add_separator()
    Filemenu.add_command(label="Exit", command=quitApp)
    Menubar.add_cascade(label="File", menu=Filemenu)
    #File menu ends


    # Edit Menu Starts
    Editmenu = Menu(Menubar, tearoff=0)
    Editmenu.add_command(label="Cut", command=cut)
    Editmenu.add_command(label="Copy", command=copy)
    Editmenu.add_command(label="Paste", command=paste)
    Menubar.add_cascade(label="Edit", menu=Editmenu)
    # Edit menu Ends

    # Help menu starts
    Helpmenu = Menu(Menubar, tearoff=0)
    Helpmenu.add_command(label="About Notepad", command=about)
    Menubar.add_cascade(label="Help", menu=Helpmenu)
    # Help menu ends
    root.config(menu=Menubar)

    # Adding scrollbar 
    Scroll = Scrollbar(TextArea)
    Scroll.pack(side=RIGHT, fill=Y)
    Scroll.config(command=TextArea.yview)
    TextArea.config(yscrollcommand=Scroll.set)

    root.mainloop()