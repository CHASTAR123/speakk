from tkinter import *
import speech_recognition as sr
from tkinter import messagebox
from tkinter.filedialog import asksaveasfile

screen = Tk()
screen.title('Speak to Text')
screen.geometry('600x800')
screen.config(background='cyan')

Label(screen,text = 'Speak to text').pack(pady= 20)

Textbox = Text(screen, width= 40, height = 5)
Textbox.pack(pady = 20)

def translator():
    r = sr.Recognizer() # initialsed the reconiser
    with sr.Microphone() as src:
        print('Start Speaking')
        audio = r.listen(src)
        try:
            text = r.recognize_google(audio)
        except:
            text = "Sorry could'nt reconize your audio"
        print(text)
        Textbox.insert(END, text)
def save():
    file= asksaveasfile()
    if file:
        Textbox.get(1.0, END)
    else:
        messagebox.showwarning('Warning', 'text not saved')


Button(screen, text = 'Click to Speak', command= translator).pack(pady = 20)
Button(screen, text= 'Click to Save', command= save).pack(pady = 20)

screen.mainloop()