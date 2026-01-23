import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
import random
import os
import json
import threading

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game - Class Edition")
        self.root.state('zoomed')
        self.root.resizable(True, True)
        
        # Configuration
        self.background_path = "background.jpg"
        self.background_url = "https://t4.ftcdn.net/jpg/05/79/54/53/360_F_579545387_6JuKZXKyBuvrGTVxcCIXPZnE5cr41vC9.jpg"
        
        # Load Data
        self.word_descriptions = self.load_data()
        self.used_words = set()
        
        # Game State
        self.word = ""
        self.description = ""
        self.guessed_word = []
        self.tries = 6
        self.guessed_letters = set() # Track what user has pressed to prevent double inputs
        
        # UI Setup
        self.setup_background()
        self.create_widgets()
        
        # Start Game
        self.reset_game()
        
        # Bindings
        self.root.bind('<Configure>', self.resize_background)
        self.root.bind('<Key>', self.on_key_press)

    def load_data(self):
        """Loads student data from JSON file."""
        try:
            with open('students.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            messagebox.showerror("Error", "students.json file not found!")
            return {"000": "ERROR NO DATA FOUND"}

    def setup_background(self):
        """Downloads background in a separate thread to avoid freezing UI."""
        if not os.path.exists(self.background_path):
            # We run this in a thread so the app opens immediately even if internet is slow
            threading.Thread(target=self.download_image, daemon=True).start()

    def download_image(self):
        try:
            response = requests.get(self.background_url, timeout=5)
            if response.status_code == 200:
                with open(self.background_path, 'wb') as file:
                    file.write(response.content)
                # Refresh background once downloaded
                self.resize_background(None)
        except Exception as e:
            print(f"Background download failed: {e}")

    def create_widgets(self):
        # Background Label
        self.bg_label = tk.Label(self.root, bg="#333") # Default gray if image fails
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Main Layout
        self.title_label = tk.Label(self.root, text="Hangman Game", font=("Arial", 24, "bold"), fg="white", bg="#000000")
        self.title_label.pack(pady=10)

        self.clue_label = tk.Label(self.root, text="", font=("Arial", 16), fg="yellow", bg="#000000")
        self.clue_label.pack(pady=10)

        self.word_label = tk.Label(self.root, text="", font=("Arial", 20), fg="white", bg="#000000")
        self.word_label.pack(pady=10)

        self.info_label = tk.Label(self.root, text="", font=("Arial", 14), fg="white", bg="#000000")
        self.info_label.pack(pady=10)

        self.canvas = tk.Canvas(self.root, width=200, height=250, bg="#ffffff", highlightthickness=0)
        self.canvas.pack(pady=10)

        # Buttons Container
        self.buttons_frame = tk.Frame(self.root, bg="#000000")
        self.buttons_frame.pack(pady=10)
        
        self.letter_buttons = {}
        self.create_grid_buttons("ABCDEFGHIJKLMNOPQRSTUVWXYZ", 0)
        self.create_grid_buttons("0123456789", 4) # Start numbers lower down

        self.reset_button = tk.Button(self.root, text="Restart Game", font=("Arial", 14), command=self.reset_game, bg="#333", fg="white")
        self.reset_button.pack(pady=20)

    def create_grid_buttons(self, chars, start_row):
        """Helper to create buttons dynamically"""
        for i, char in enumerate(chars):
            # Calculate grid position (max 9 columns)
            row = start_row + (i // 9)
            col = i % 9
            
            btn = tk.Button(self.buttons_frame, text=char, font=("Arial", 12), width=4,
                            command=lambda c=char: self.process_guess(c), 
                            bg="#555", fg="white", relief="raised")
            btn.grid(row=row, column=col, padx=4, pady=4)
            self.letter_buttons[char] = btn

    def get_new_word(self):
        unused_words = [word for word in self.word_descriptions if word not in self.used_words]
        if not unused_words:
            self.used_words.clear()
            unused_words = list(self.word_descriptions.keys())
        new_word = random.choice(unused_words)
        self.used_words.add(new_word)
        return new_word

    def reset_game(self):
        self.word = self.get_new_word()
        self.description = self.word_descriptions[self.word]
        self.guessed_word = ["_"] * len(self.word)
        self.tries = 6
        self.guessed_letters.clear() 
        
        # UI Updates
        self.word_label.config(text=" ".join(self.guessed_word))
        self.clue_label.config(text=f"Clue: {self.description}")
        self.info_label.config(text=f"Chances left: {self.tries} | Found: 0/{len(self.word)}")
        
        self.draw_hangman()
        
        # Reset all buttons
        for char, btn in self.letter_buttons.items():
            btn.config(state=tk.NORMAL, text=char, fg="white", bg="#555")

    def process_guess(self, char):
        """Combined logic for letters and numbers"""
        char = str(char).upper()
        
        # Prevent checking the same character twice (fixes keyboard bug)
        if char in self.guessed_letters:
            return
            
        self.guessed_letters.add(char)
        
        # Update Button Visuals
        if char in self.letter_buttons:
            self.letter_buttons[char].config(state=tk.DISABLED, fg="red", bg="#222")

        # Game Logic
        if char in self.word:
            for i, l in enumerate(self.word):
                if l == char:
                    self.guessed_word[i] = char
            self.word_label.config(text=" ".join(self.guessed_word))
        else:
            self.tries -= 1
            self.draw_hangman()

        # Check Win/Loss
        found_count = len([c for c in self.guessed_word if c != "_"])
        self.info_label.config(text=f"Chances left: {self.tries} | Found: {found_count}/{len(self.word)}")

        if "_" not in self.guessed_word:
            messagebox.showinfo("Victory!", f"Correct! The student is {self.description}")
            self.reset_game()
        elif self.tries == 0:
            messagebox.showerror("Game Over", f"You lost! The ID was '{self.word}'\nStudent: {self.description}")
            self.reset_game()

    def draw_hangman(self):
        self.canvas.delete("all")
        # Base pole (Always drawn)
        self.canvas.create_line(20, 230, 180, 230, width=3) # Base
        self.canvas.create_line(100, 230, 100, 20, width=3) # Pole
        self.canvas.create_line(100, 20, 150, 20, width=3)  # Top
        self.canvas.create_line(150, 20, 150, 50, width=3)  # Rope

        # Body parts based on missing tries (Reverse order 5 -> 0)
        if self.tries < 6: self.canvas.create_oval(130, 50, 170, 90, width=2)   # Head
        if self.tries < 5: self.canvas.create_line(150, 90, 150, 160, width=2)  # Body
        if self.tries < 4: self.canvas.create_line(150, 100, 130, 140, width=2) # Left Arm
        if self.tries < 3: self.canvas.create_line(150, 100, 170, 140, width=2) # Right Arm
        if self.tries < 2: self.canvas.create_line(150, 160, 130, 200, width=2) # Left Leg
        if self.tries < 1: self.canvas.create_line(150, 160, 170, 200, width=2) # Right Leg

    def on_key_press(self, event):
        key = event.char.upper()
        # Only process if it's a valid character and hasn't been guessed yet
        if (key in self.letter_buttons) and (key not in self.guessed_letters):
            self.process_guess(key)

    def resize_background(self, event):
        if not os.path.exists(self.background_path):
            return
            
        # Optional: Add a check to prevent resizing too frequently (lag)
        try:
            # If event is None (manual call), use window size
            w = event.width if event else self.root.winfo_width()
            h = event.height if event else self.root.winfo_height()
            
            # Avoid errors on minimized window
            if w < 10 or h < 10: return

            image = Image.open(self.background_path)
            image = image.resize((w, h), Image.Resampling.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(image)
            self.bg_label.config(image=self.bg_photo)
        except Exception:
            pass

if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()