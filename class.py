import requests
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import messagebox
import random
import os

def download_image(url, save_path):
    response = requests.get(url)
    if response.status_code == 200:
        with open(save_path, 'wb') as file:
            file.write(response.content)

background_url = "https://t4.ftcdn.net/jpg/05/79/54/53/360_F_579545387_6JuKZXKyBuvrGTVxcCIXPZnE5cr41vC9.jpg"
background_path = "background.jpg"
if not os.path.exists(background_path):
    download_image(background_url, background_path)

word_descriptions = {
"23B81A0565": "GADDALA ABHILASH",
"23B81A0566": "ANUPATI ABHINAV",
"23B81A0567": "RACHAMALLA ADITHYA",
"23B81A0568": "CHITTIMALLA ADITHYA ABHIRAM",
"23B81A0569": "NELLUTLA AKSHITH",
"23B81A0570": "KONTHAM AKSHITHA",
"23B81A0571": "GAYARU AKSHITHA",
"23B81A0572": "POCHAM REDDY ANJALI",
"23B81A0573": "ARIYA THASMEEN",
"23B81A0574": "MANDLA ASMITA REDDY",
"23B81A0575": "KATAKAM DEEKSHITHA",
"23B81A0576": "MADINENI DILEEP KRISHNA",
"23B81A0577": "SURISHETTY HARIVALLABHA SAI",
"23B81A0578": "JULAKANTI HARSHITH REDDY",
"23B81A0579": "HARSHITH YENNAM",
"23B81A0580": "GEEREDDY JASHWANTH REDDY",
"23B81A0581": "GADDAM JYOTSNA REDDY",
"23B81A0582": "KANISHK VELIVELA",
"23B81A0583": "ARRAM LAHARI",
"23B81A0584": "YENNA MADHURIKA",
"23B81A0585": "AMBATI MAHITHA",
"23B81A0586": "SHAIK MUDABBIR UL HASSAIN",
"23B81A0587": "PALLAKONDA NANDHIKA",
"23B81A0588": "BANOTHU NARESH",
"23B81A0589": "BITLA NIHAN REDDY",
"23B81A0590": "SIGA NITHIN",
"23B81A0591": "J NITISH",
"23B81A0592": "BALNE PRAJEETH REDDY",
"23B81A0593": "SERIGUDEM PRANATHI REDDY",
"23B81A0594": "KUDUKA PRANAY KUMAR",
"23B81A0595": "NALLA PRANEETH",
"23B81A0596": "PARIMI PURANJAY LAXMI NARASIMHA",
"23B81A0597": "BANAVATH RAGAVI",
"23B81A0598": "NARLA RASHMIKA",
"23B81A0599": "REGATTE SAHITH REDDY",
"23B81A05A0": "NEMALI SAI CHARAN",
"23B81A05A1": "CHUNCHU SAMANVITHA",
"23B81A05A2": "MOHAMMED SAMEER",
"23B81A05A3": "SABAVATH SAMKI",
"23B81A05A4": "MUSHAM SANTHOSH KUMAR",
"23B81A05A5": "TALLA SHIVA BALAJI",
"23B81A05A6": "BATHINI SHRAVYA",
"23B81A05A7": "GUVALA SHRUTHI",
"23B81A05A8": "POLEPAKA SIDDARTHA",
"23B81A05A9": "DHARAVATH SOHAN",
"23B81A05B0": "AITHAGONI SPANDANA",
"23B81A05B1": "KOVURU SREENIDHI",
"23B81A05B2": "BOORLA SREERAMACHANDRA",
"23B81A05B3": "SRICHARANPRANAV DODDASOMAYAJULU",
"23B81A05B4": "SINGI REDDY SRIKESH REDDY",
"23B81A05B5": "CHALLAGUNDLA SRUJANA",
"23B81A05B6": "BELIDE SRUTHI",
"23B81A05B7": "NEMMANI SURYA TEJA",
"23B81A05B8": "DHARAVATH SWARAJ KUMAR",
"23B81A05B9": "GADDAM TEJESH",
"23B81A05C0": "NIMMAGADDA TRISHA",
"23B81A05C1": "THANDU VAISHNAV",
"23B81A05C2": "GADHE VARUN",
"23B81A05C3": "TADEPALLI VENKATA SATYA REVANTH",
"23B81A05C4": "MUDUGANTI VIGNAY REDDY",
"23B81A05C5": "BANDA VIJAYA LAXMI",
"23B81A05C6": "VELADANDI VISHWANAATH",
"23B81A05C7": "S B VISHWANATH GUPTA",
"23B81A05C8": "PABBA YASASWI KUMAR"

}

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")
        self.root.state('zoomed')
        self.root.resizable(True, True)
        self.used_words = set()
        self.word = self.get_new_word()
        self.description = word_descriptions[self.word]
        self.guessed_word = ["_"] * len(self.word)
        self.tries = 6
        self.create_widgets()
        self.root.bind('<Configure>', self.resize_background)
        self.root.bind('<Key>', self.on_key_press)

    def create_widgets(self):
        self.bg_image = Image.open(background_path)
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        self.bg_label = tk.Label(self.root, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        self.title_label = tk.Label(self.root, text="Hangman Game", font=("Arial", 24, "bold"), fg="white", bg="#000000")
        self.title_label.pack(pady=10)
        self.clue_label = tk.Label(self.root, text=f"Clue: {self.description}", font=("Arial", 16), fg="yellow", bg="#000000")
        self.clue_label.pack(pady=10)
        self.word_label = tk.Label(self.root, text=" ".join(self.guessed_word), font=("Arial", 20), fg="white", bg="#000000")
        self.word_label.pack(pady=10)
        self.info_label = tk.Label(self.root, text=f"Chances left: {self.tries} | Found: 0/{len(self.word)}", font=("Arial", 14), fg="white", bg="#000000")
        self.info_label.pack(pady=10)
        self.canvas = tk.Canvas(self.root, width=200, height=250, bg="#ffffff", highlightthickness=0)
        self.canvas.pack(pady=10)
        self.draw_hangman()
        self.buttons_frame = tk.Frame(self.root, bg="#000000")
        self.buttons_frame.pack(pady=10)
        self.create_letter_buttons()
        self.create_number_buttons()
        self.reset_button = tk.Button(self.root, text="Restart Game", font=("Arial", 14), command=self.reset_game, bg="#333", fg="white")
        self.reset_button.pack(pady=10)

    def create_letter_buttons(self):
        self.buttons = {}
        for i, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
            button = tk.Button(self.buttons_frame, text=letter, font=("Arial", 14), width=3,
                                command=lambda l=letter: self.guess_letter(l), bg="#555", fg="white", relief="raised")
            button.grid(row=i // 9, column=i % 9, padx=5, pady=5)
            self.buttons[letter] = button

    def create_number_buttons(self):
        self.number_buttons_frame = tk.Frame(self.root, bg="#000000")
        self.number_buttons_frame.pack(pady=10)
        self.number_buttons = {}
        for i in range(10):
            button = tk.Button(self.number_buttons_frame, text=str(i), font=("Arial", 14), width=3,
                                command=lambda n=i: self.guess_number(n), bg="#555", fg="white", relief="raised")
            button.grid(row=i // 5, column=i % 5, padx=5, pady=5)
            self.number_buttons[str(i)] = button

    def draw_hangman(self):
        parts = [
            lambda: self.canvas.create_line(20, 230, 180, 230),
            lambda: self.canvas.create_line(100, 230, 100, 20),
            lambda: self.canvas.create_line(100, 20, 150, 20),
            lambda: self.canvas.create_line(150, 20, 150, 50),
            lambda: self.canvas.create_oval(130, 50, 170, 90),
            lambda: self.canvas.create_line(150, 90, 150, 160),
            lambda: self.canvas.create_line(150, 100, 130, 140),
            lambda: self.canvas.create_line(150, 100, 170, 140),
            lambda: self.canvas.create_line(150, 160, 130, 200),
            lambda: self.canvas.create_line(150, 160, 170, 200),
        ]
        self.canvas.delete("all")
        for i in range(6 - self.tries):
            parts[i]()

    def guess_letter(self, letter):
        button = self.buttons[letter]
        button.config(state=tk.DISABLED, text=f"{letter}", fg="red")
        if letter in self.word:
            for i, l in enumerate(self.word):
                if l == letter:
                    self.guessed_word[i] = letter
            self.word_label.config(text=" ".join(self.guessed_word))
        else:
            self.tries -= 1
            self.draw_hangman()
        correct_letters_found = len([char for char in self.guessed_word if char != "_"])
        self.info_label.config(text=f"Chances left: {self.tries} | Found: {correct_letters_found}/{len(self.word)}")
        if "_" not in self.guessed_word:
            messagebox.showinfo("Game Over", "Congratulations! You guessed the word!")
            self.reset_game()
        elif self.tries == 0:
            messagebox.showerror("Game Over", f"You lost! The word was '{self.word}'.")
            self.reset_game()

    def guess_number(self, number):
        number_str = str(number)
        button = self.number_buttons[number_str]
        button.config(state=tk.DISABLED, text=f"{number_str}", fg="red")
        if number_str in self.word:
            for i, l in enumerate(self.word):
                if l == number_str:
                    self.guessed_word[i] = number_str
            self.word_label.config(text=" ".join(self.guessed_word))
        else:
            self.tries -= 1
            self.draw_hangman()
        correct_letters_found = len([char for char in self.guessed_word if char != "_"])
        self.info_label.config(text=f"Chances left: {self.tries} | Found: {correct_letters_found}/{len(self.word)}")
        if "_" not in self.guessed_word:
            messagebox.showinfo("Game Over", "Congratulations! You guessed the word!")
            self.reset_game()
        elif self.tries == 0:
            messagebox.showerror("Game Over", f"You lost! The word was '{self.word}'.")
            self.reset_game()

    def get_new_word(self):
        unused_words = [word for word in word_descriptions if word not in self.used_words]
        if not unused_words:
            self.used_words.clear()  # Reset if no unused words are left
            unused_words = list(word_descriptions.keys())
        new_word = random.choice(unused_words)
        self.used_words.add(new_word)
        return new_word

    def reset_game(self):
        self.word = self.get_new_word()
        self.description = word_descriptions[self.word]
        self.guessed_word = ["_"] * len(self.word)
        self.tries = 6
        self.word_label.config(text=" ".join(self.guessed_word))
        self.clue_label.config(text=f"Clue: {self.description}")
        self.draw_hangman()
        for letter, button in self.buttons.items():
            button.config(state=tk.NORMAL, text=letter, fg="white")
        for number, button in self.number_buttons.items():
            button.config(state=tk.NORMAL, text=number, fg="white")
        self.info_label.config(text=f"Chances left: {self.tries} | Found: 0/{len(self.word)}")

    def resize_background(self, event):
        bg_image = Image.open(background_path)
        bg_image = bg_image.resize((event.width, event.height), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_image)
        self.bg_label.config(image=self.bg_photo)

    def on_key_press(self, event):
        key = event.char.upper()
        if key in self.buttons:
            self.guess_letter(key)
        elif key.isdigit():
            self.guess_number(key)

if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
