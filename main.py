from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"

try:
    data = pandas.read_csv("data/french_words_to_learn.csv")
except FileNotFoundError:
    data = pandas.read_csv("data/french_words.csv")

dict = data.to_dict(orient="records")

#GENERATE RANDOM WORD
def generate():
    global word_pair, timer
    window.after_cancel(timer)
    word_pair = random.choice(dict)
    french_word = word_pair["French"]
    canvas.itemconfig(image, image=front_img)
    canvas.itemconfig(title, text="French", fill="black")
    canvas.itemconfig(word_label, text=french_word, fill="black")
    timer = window.after(3000, flipcard)

def flipcard():
    canvas.itemconfig(image, image=back_img)
    english_word = word_pair["English"]
    canvas.itemconfig(title, text="English", fill="white")
    canvas.itemconfig(word_label, text=english_word, fill="white")

def known():
    dict.remove(word_pair)
    dataframe = pandas.DataFrame(dict)
    dataframe.to_csv("data/french_words_to_learn.csv", index=False)
    generate()

#UI SETUP
window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
front_img = PhotoImage(file="images/card_front.png")
back_img = PhotoImage(file="images/card_back.png")
image = canvas.create_image(400, 263, image=front_img)
title = canvas.create_text(400, 150, text="Title", font=("Ariel", 40, "italic"))
word_label = canvas.create_text(400, 263, text="Word", font=("Ariel", 60, "bold"))
canvas.grid(column=0, row=0, columnspan=2)

cross_img = PhotoImage(file="images/wrong.png")
cross_button = Button(image=cross_img, highlightthickness=0, command=generate)
cross_button.grid(column=0, row=1)

check_img = PhotoImage(file="images/right.png")
check_button = Button(image=check_img, highlightthickness=0, command=known)
check_button.grid(column=1, row=1)

timer = window.after(3000, flipcard)
generate()

window.mainloop()
