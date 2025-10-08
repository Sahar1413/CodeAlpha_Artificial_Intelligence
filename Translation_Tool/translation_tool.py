#!/usr/bin/env python3
from tkinter import *
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

def translate_text():
    text = input_text.get("1.0", "end-1c")
    src_lang = src_lang_var.get()
    dest_lang = dest_lang_var.get()

    try:
        translated = GoogleTranslator(source=src_lang, target=dest_lang).translate(text)
        output_text.delete("1.0", END)
        output_text.insert(END, translated)
    except Exception as e:
        output_text.delete("1.0", END)
        output_text.insert(END, f"❌ Error: {e}")

def speak_text():
    text = output_text.get("1.0", "end-1c")
    if text.strip():
        tts = gTTS(text=text, lang=dest_lang_var.get())
        tts.save("translated_audio.mp3")
        os.system("mpg123 translated_audio.mp3")

# GUI
root = Tk()
root.title("🌐 Language Translation Tool")
root.geometry("500x400")

Label(root, text="Enter Text:", font=("Arial", 12, "bold")).pack()
input_text = Text(root, height=5, width=50)
input_text.pack(pady=5)

frame = Frame(root)
frame.pack(pady=5)

Label(frame, text="From:").grid(row=0, column=0, padx=5)
src_lang_var = StringVar(value="en")
Entry(frame, textvariable=src_lang_var, width=10).grid(row=0, column=1)

Label(frame, text="To:").grid(row=0, column=2, padx=5)
dest_lang_var = StringVar(value="fr")
Entry(frame, textvariable=dest_lang_var, width=10).grid(row=0, column=3)

Button(root, text="Translate", command=translate_text, bg="#4CAF50", fg="white").pack(pady=5)
output_text = Text(root, height=5, width=50)
output_text.pack(pady=5)

Button(root, text="🔊 Speak Translation", command=speak_text, bg="#2196F3", fg="white").pack(pady=5)

root.mainloop()
