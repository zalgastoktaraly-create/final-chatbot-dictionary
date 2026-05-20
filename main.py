from tkinter import *

translations = {
    "собака": "dog",
    "кошка": "cat",
    "дом": "house",
    "машина": "car",
    "яблоко": "apple",
    "вода": "water",
    "книга": "book",
    "школа": "school",
    "окно": "window",
    "стол": "table",
    "телефон": "phone",
    "дерево": "tree",
    "солнце": "sun",
    "луна": "moon",
    "молоко": "milk"
}

def send_message():
    word = entry.get().lower()

    if word == "":
        chat.insert(END, "Бот: Введите слово!\n\n")
    else:
        chat.insert(END, f"Ты: {word}\n")

        if word in translations:
            chat.insert(END, f"Бот: {translations[word]}\n\n")
        else:
            chat.insert(END, "Бот: Слово не найдено\n\n")

    entry.delete(0, END)

def clear_chat():
    chat.delete(1.0, END)

window = Tk()
window.title("Dictionary ChatBot")
window.geometry("500x550")
window.configure(bg="#BFEFFF")

title_label = Label(
    window,
    text="Русско-Английский ChatBot",
    font=("Arial", 18, "bold"),
    bg="#BFEFFF",
    fg="darkblue"
)
title_label.pack(pady=10)

chat = Text(
    window,
    width=50,
    height=18,
    font=("Arial", 12),
    bg="white"
)
chat.pack(pady=10)

chat.insert(END, "Бот: Привет! Введите русское слово для перевода.\n\n")

entry = Entry(
    window,
    width=30,
    font=("Arial", 14)
)
entry.pack(pady=10)

send_button = Button(
    window,
    text="Отправить",
    font=("Arial", 12),
    bg="darkblue",
    fg="white",
    command=send_message
)
send_button.pack(pady=5)

clear_button = Button(
    window,
    text="Очистить чат",
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=clear_chat
)
clear_button.pack(pady=5)

window.bind('<Return>', lambda event: send_message())

window.mainloop()