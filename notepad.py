from tkinter import *
from PIL import Image,ImageTk
from tkinter.messagebox import showinfo
from tkinter.filedialog import askopenfilename,asksaveasfilename
import os
#file funtion
def Newfile():
    global file
    root.title("This is your new Notepad file")
    file=None
    text_Area.delete(1.0,END)

def openfile():
    global file
    file=askopenfilename(defaultextension='.txt',filetypes=[('Allfile','*.*'),('Text Document','*.txt')])
    if file == '':
        file=None

    else:
        root.title(os.path.basename(file)+'- NotePade')
        text_Area.delete(1.0,END)
        f=open(file,'r')
        text_Area.insert(1.0,f.read())
        f.close
def Savefile():
    global file
    if file == None:
        file=asksaveasfilename(initialfile='Untiteld.txt',defaultextension='.txt',filetypes=[('Allfile','*.*'),('Text Document','*.txt')])
        if file == '':
            file=None
        else:
            with open(file,'w') as f:
                f.write(text_Area.get(1.0,END))
            root.title(os.path.basename(file)+'- Notepad')
            print('File Saved')
def Appexit():
    root.destroy()
#edit function 

def Cut():
    text_Area.event_generate(('<<Cut>>'))

def Copy():
    text_Area.event_generate(('<<Copy>>'))
def Paste():
    text_Area.event_generate(('<<Paste>>'))
#help function

def Aboutapp():
    showinfo('About Notepad','''This application is a lightweight text editor built with Python and Tkinter.
It provides a clean interface for writing, editing, and saving notes.
Version: 1.0
Developer: [DUA SHAIKH]
Made with ❤️ using Python''')


if __name__== '__main__':
 
    root=Tk()
    root.geometry('644x788')
    root.title('Notepad')
    try:
        file=Image.open(r'C:\Users\fc\Pictures\Camera Roll\data\All Gui tkinter course\notepad icon.jpg')
        image=ImageTk.PhotoImage(file)
        root.iconphoto(False,image)
    except Exception as e:
        print(f'error {e}')

    text_Area=Text(root,font=('Lucida 15 bold'))
    file=None
    text_Area.pack(expand=True,fill=BOTH)
    
    #let's create a menu bar    
    MenuBar=Menu(root)
    
    #file menu Starts
    fileMenu=Menu(MenuBar,tearoff=0)
    
    #To open a file
    fileMenu.add_command(label='New',command=Newfile)
    
    #To open a already existing file 
    fileMenu.add_command(label='Open',command=openfile)

    #To save a current file
    fileMenu.add_command(label='Save',command=Savefile)
    fileMenu.add_separator()

    #To exit the app
    fileMenu.add_command(label='Exit',command=Appexit)
    MenuBar.add_cascade(label='file',menu=fileMenu)
    #file menu End

    #Edit menu Start

    #to cut copy paste
    EditMenu=Menu(MenuBar,tearoff=0)

    EditMenu.add_command(label='cut',command=Cut)

    #To open a file
    EditMenu.add_command(label='copy',command=Copy)
    
    #To open a already existing file 
    EditMenu.add_command(label='paste',command=Paste)

    
    MenuBar.add_cascade(label='Edit',menu=EditMenu)
    #Edit menu End

    #Help menu Start

    Helpmenu=Menu(MenuBar,tearoff=0)
    Helpmenu.add_command(label='About',command=Aboutapp)
    MenuBar.add_cascade(label='Help',menu=Helpmenu)

    #Help menu End

    root.config(menu=MenuBar)

    #Create scrollbar using lacture number 22
    scrollbar=Scrollbar(text_Area)
    scrollbar.pack(fill=Y,side='right')
    scrollbar.config(command=text_Area.yview)
    text_Area.config(yscrollcommand=scrollbar.set)

    root.mainloop()