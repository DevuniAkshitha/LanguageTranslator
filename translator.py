from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}
def translate_text():
    text = input_text.get("1.0", END).strip()
    source = source_lang.get()
    target = target_lang.get()
    if text == "":
        output_text.delete("1.0", END)
        output_text.insert(END, "Please enter some text.")
        return
    try:
        translated = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)
        output_text.delete("1.0", END)
        output_text.insert(END, translated)
    except Exception as e:
        output_text.delete("1.0", END)
        output_text.insert(END, "Error: " + str(e))
window = Tk()
window.title("Language Translation Tool")
window.geometry("600x500")
Label(window,
      text="Language Translation Tool",
      font=("Arial", 18, "bold")).pack(pady=10)
Label(window, text="Enter Text").pack()
input_text = Text(window, height=6, width=60)
input_text.pack()
frame = Frame(window)
frame.pack(pady=10)
Label(frame, text="Source Language").grid(row=0, column=0, padx=10)
Label(frame, text="Target Language").grid(row=0, column=1, padx=10)
source_lang = ttk.Combobox(frame, values=list(languages.keys()))
source_lang.current(0)
source_lang.grid(row=1, column=0, padx=10)
target_lang = ttk.Combobox(frame, values=list(languages.keys()))
target_lang.current(1)
target_lang.grid(row=1, column=1, padx=10)
Button(window,
       text="Translate",
       command=translate_text,
       bg="blue",
       fg="white",
       font=("Arial", 12)).pack(pady=10)
Label(window, text="Translated Text").pack()
output_text = Text(window, height=6, width=60)
output_text.pack()
window.mainloop()