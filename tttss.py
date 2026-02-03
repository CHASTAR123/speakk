from tkinter import *
from gtts import gTTS
import os

def speak():
    text = box.get()
    lang = lang_var.get()      
    tts = gTTS(text=text, lang=lang)
    tts.save("voice.mp3")
    os.system("voice.mp3")

screen = Tk()
screen.title("TTS")
screen.geometry("300x200")


box = Entry(screen, width=30)
box.pack(pady=10)


lang_var = StringVar()
lang_var.set("en") 

Label(screen, text="Language:").pack()
OptionMenu(screen, lang_var, "en", "fr", "es").pack()

Button(screen, text="click to Speak",command=speak).pack(pady=10)

screen.mainloop()
