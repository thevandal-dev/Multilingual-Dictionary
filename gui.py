
import tkinter as tk
from tkinter import ttk
import igbo
import igala
import yoruba
import edo
import hausa

# Main window
root = tk.Tk()
root.title("NaijaLingua - Multilingual Dictionary")
root.geometry("700x550")
root.resizable(False, False)
root.configure(bg="#101827")

# Heading
tk.Label(
    root,
    text="NaijaLingua",
    font=("Arial", 28, "bold"),
    bg="#101827",
    fg="#00D4AA"
).pack(pady=(30, 5))

tk.Label(
    root,
    text="English to Nigerian Languages Dictionary",
    font=("Arial", 12),
    bg="#101827",
    fg="white"
).pack(pady=5)

# Language selection
tk.Label(
    root,
    text="Select a language",
    font=("Arial", 12),
    bg="#101827",
    fg="white"
).pack(pady=(30, 8))

language = ttk.Combobox(
    root,
    values=["Igbo", "Igala", "Yoruba", "Edo", "Hausa"],
    state="readonly",
    font=("Arial", 12),
    width=30
)
language.pack()
language.set("Igbo")

# Word input
tk.Label(
    root,
    text="Enter an English word",
    font=("Arial", 12),
    bg="#101827",
    fg="white"
).pack(pady=(25, 8))

word_entry = tk.Entry(root, font=("Arial", 14), width=32)
word_entry.pack(ipady=7)

# Translation function

def translate():
    word = word_entry.get().strip().lower()
    selected_language = language.get()

    if not word:
        result_label.config(text="Please enter a word!")
        return

    if selected_language == "Igbo":
        dictionary = igbo.igbo_dictionary

    elif selected_language == "Igala":
        dictionary = igala.igala_dictionary
    elif selected_language == "Yoruba":
     dictionary = yoruba.yoruba_dictionary
    elif selected_language == "Edo":
        dictionary = edo.edo_dictionary
    elif selected_language == "Hausa":
     dictionary = hausa.hausa_dictionary
    else:
        result_label.config(text="This language is coming soon!")
        return

    translation = dictionary.get(word)

    if translation:
        result_label.config(
            text=f"{selected_language}: {translation}"
        )
    else:
        result_label.config(text="Word not found in dictionary.")


    translation = dictionary.get(word)

    if translation:
        result_label.config(
            text=f"{selected_language}: {translation}"
        )
    else:
        result_label.config(text="Word not found in dictionary.")

# Translate button
tk.Button(
    root,
    text="TRANSLATE",
    command=translate,
    font=("Arial", 12, "bold"),
    bg="#00D4AA",
    fg="#101827",
    width=20,
    pady=8
).pack(pady=20)

# Result
result_label = tk.Label(
    root,
    text="Your translation will appear here",
    font=("Arial", 14, "bold"),
    bg="#101827",
    fg="#00D4AA"
)
result_label.pack(pady=10)

# Enter key also translates
word_entry.bind("<Return>", lambda event: translate())

root.mainloop()
