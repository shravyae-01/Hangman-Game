
import tkinter as tk
from tkinter import messagebox
import random

# ---------------- WORD DATABASE ----------------

WORDS = {
    "Technology": [
        "PYTHON", "COMPUTER", "ALGORITHM", "DATABASE",
        "SOFTWARE", "INTERNET", "KEYBOARD", "ROBOT",
        "ARTIFICIAL", "PROGRAMMING", "CYBERSECURITY",
        "MACHINE", "NETWORK", "DEVELOPER", "VARIABLE",
        "FUNCTION", "WEBSITE", "APPLICATION", "CLOUD",
        "BLOCKCHAIN"
    ],
    "Science": [
        "GRAVITY", "MOLECULE", "ELECTRON", "PLANET",
        "GALAXY", "ENERGY", "BIOLOGY", "CHEMISTRY",
        "PHYSICS", "NEUTRON", "REACTION", "TELESCOPE",
        "ATOM", "SOLAR", "EVOLUTION", "ECOSYSTEM",
        "VITAMIN", "OXYGEN", "GENETICS", "UNIVERSE"
    ],
    "Animals": [
        "ELEPHANT", "GIRAFFE", "DOLPHIN", "PENGUIN",
        "KANGAROO", "CHEETAH", "BUTTERFLY", "TIGER",
        "LEOPARD", "CROCODILE", "RABBIT", "MONKEY",
        "PEACOCK", "OCTOPUS", "FLAMINGO", "ZEBRA",
        "PANDA", "EAGLE", "TORTOISE", "SQUIRREL"
    ],
    "Countries": [
        "INDIA", "JAPAN", "CANADA", "AUSTRALIA",
        "GERMANY", "BRAZIL", "SINGAPORE", "FRANCE",
        "ITALY", "NEPAL", "THAILAND", "MALAYSIA",
        "SWITZERLAND", "ARGENTINA", "PORTUGAL",
        "MEXICO", "INDONESIA", "NORWAY", "EGYPT"
    ],
    "General Knowledge": [
        "EDUCATION", "KNOWLEDGE", "CREATIVITY",
        "ADVENTURE", "CHALLENGE", "DISCOVERY",
        "HAPPINESS", "SUCCESS", "FESTIVAL",
        "CULTURE", "FREEDOM", "FRIENDSHIP",
        "CONFIDENCE", "LEADERSHIP", "INNOVATION",
        "EXPERIENCE", "DREAM", "FUTURE"
    ]
}

MAX_WRONG = 6

# ---------------- COLORS ----------------

BG = "#10172A"
CARD = "#1C2742"
ACCENT = "#8B7CFF"
WHITE = "#F7F8FF"
MUTED = "#AAB4CC"
GREEN = "#35D39A"
RED = "#FF6680"
YELLOW = "#FFD166"

# ---------------- GAME WINDOW ----------------

root = tk.Tk()
root.title("HANGMAN - Ultimate Word Challenge")
root.geometry("950x720")
root.minsize(800, 650)
root.configure(bg=BG)

category = ""
word = ""
guessed = set()
wrong = 0
score = 0
round_number = 0
game_over = False

# ---------------- HEADER ----------------

header = tk.Frame(root, bg=BG)
header.pack(fill="x", pady=(18, 5))

tk.Label(
    header,
    text="H A N G M A N",
    font=("Segoe UI", 27, "bold"),
    bg=BG,
    fg=WHITE
).pack()

tk.Label(
    header,
    text="THINK SMART • GUESS RIGHT • WIN BIG",
    font=("Segoe UI", 10, "bold"),
    bg=BG,
    fg=ACCENT
).pack(pady=4)

# ---------------- SCORE CARD ----------------

score_frame = tk.Frame(root, bg=CARD)
score_frame.pack(fill="x", padx=35, pady=12)

score_label = tk.Label(
    score_frame, text="SCORE: 0",
    font=("Segoe UI", 12, "bold"),
    bg=CARD, fg=GREEN
)
score_label.pack(side="left", padx=25, pady=13)

round_label = tk.Label(
    score_frame, text="ROUND: 0",
    font=("Segoe UI", 12, "bold"),
    bg=CARD, fg=YELLOW
)
round_label.pack(side="right", padx=25, pady=13)

# ---------------- MAIN AREA ----------------

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=35)

left = tk.Frame(main, bg=CARD, width=310)
left.pack(side="left", fill="both", padx=(0, 12))
left.pack_propagate(False)

right = tk.Frame(main, bg=CARD)
right.pack(side="right", fill="both", expand=True)

# ---------------- HANGMAN DRAWING ----------------

canvas = tk.Canvas(
    left, width=280, height=310,
    bg=CARD, highlightthickness=0
)
canvas.pack(pady=15)

def draw_hangman():
    canvas.delete("all")

    canvas.create_line(35, 275, 245, 275, fill=WHITE, width=4)
    canvas.create_line(75, 275, 75, 35, fill=WHITE, width=4)
    canvas.create_line(75, 35, 190, 35, fill=WHITE, width=4)
    canvas.create_line(190, 35, 190, 65, fill=WHITE, width=4)

    if wrong >= 1:
        canvas.create_oval(
            165, 65, 215, 115,
            outline=YELLOW, width=4
        )
    if wrong >= 2:
        canvas.create_line(190, 115, 190, 195, fill=WHITE, width=4)
    if wrong >= 3:
        canvas.create_line(190, 130, 150, 165, fill=WHITE, width=4)
    if wrong >= 4:
        canvas.create_line(190, 130, 230, 165, fill=WHITE, width=4)
    if wrong >= 5:
        canvas.create_line(190, 195, 155, 245, fill=WHITE, width=4)
    if wrong >= 6:
        canvas.create_line(190, 195, 225, 245, fill=WHITE, width=4)

    canvas.create_text(
        140, 295,
        text=f"Mistakes: {wrong}/{MAX_WRONG}",
        fill=RED if wrong >= 4 else MUTED,
        font=("Segoe UI", 10, "bold")
    )

# ---------------- GAME INFO ----------------

tk.Label(
    right, text="YOUR CHALLENGE",
    font=("Segoe UI", 15, "bold"),
    bg=CARD, fg=WHITE
).pack(pady=(22, 8))

category_label = tk.Label(
    right, text="Category: Technology",
    font=("Segoe UI", 11, "bold"),
    bg=CARD, fg=ACCENT
)
category_label.pack()

tk.Label(
    right, text="Guess the hidden word",
    font=("Segoe UI", 10),
    bg=CARD, fg=MUTED
).pack(pady=8)

word_label = tk.Label(
    right, text="",
    font=("Consolas", 23, "bold"),
    bg=CARD, fg=YELLOW
)
word_label.pack(pady=18)

hint_label = tk.Label(
    right, text="You have 6 chances. Good luck!",
    font=("Segoe UI", 10),
    bg=CARD, fg=MUTED,
    wraplength=500
)
hint_label.pack(pady=5)

message_label = tk.Label(
    right, text="Choose a letter to begin!",
    font=("Segoe UI", 11, "bold"),
    bg=CARD, fg=GREEN
)
message_label.pack(pady=12)

# ---------------- KEYBOARD ----------------

tk.Label(
    right, text="SELECT A LETTER",
    font=("Segoe UI", 10, "bold"),
    bg=CARD, fg=WHITE
).pack(pady=(10, 5))

keyboard_frame = tk.Frame(right, bg=CARD)
keyboard_frame.pack(pady=5)

buttons = {}

def update_word():
    display = "  ".join(
        letter if letter in guessed else "_"
        for letter in word
    )
    word_label.config(text=display)

def update_keyboard():
    for letter, button in buttons.items():
        if letter in guessed:
            button.config(
                state="disabled",
                bg="#35405C",
                fg="#8490AA"
            )

def finish_game(won):
    global game_over, score
    game_over = True

    for button in buttons.values():
        button.config(state="disabled")

    if won:
        score += 10
        score_label.config(text=f"SCORE: {score}")
        message_label.config(
            text="🎉 AMAZING! YOU WON!",
            fg=GREEN
        )
        hint_label.config(text=f"Correct word: {word}")
        messagebox.showinfo(
            "Congratulations!",
            f"You guessed it!\n\nWord: {word}\n+10 Points!"
        )
    else:
        message_label.config(
            text="GAME OVER! TRY AGAIN!",
            fg=RED
        )
        word_label.config(text="  ".join(word))
        hint_label.config(text=f"The correct word was: {word}")
        messagebox.showinfo(
            "Game Over",
            f"Better luck next time!\n\nCorrect word: {word}"
        )

def guess_letter(letter):
    global wrong

    if game_over or letter in guessed:
        return

    guessed.add(letter)

    if letter not in word:
        wrong += 1
        message_label.config(
            text=f"Oops! {letter} is not in the word.",
            fg=RED
        )
    else:
        message_label.config(
            text=f"Great! {letter} is correct!",
            fg=GREEN
        )

    draw_hangman()
    update_word()
    update_keyboard()

    if all(letter in guessed for letter in word):
        finish_game(True)
    elif wrong >= MAX_WRONG:
        finish_game(False)

def create_keyboard():
    for widget in keyboard_frame.winfo_children():
        widget.destroy()

    buttons.clear()

    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    for index, letter in enumerate(letters):
        button = tk.Button(
            keyboard_frame,
            text=letter,
            width=3,
            font=("Segoe UI", 9, "bold"),
            bg="#35446B",
            fg=WHITE,
            activebackground=ACCENT,
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            command=lambda l=letter: guess_letter(l)
        )

        button.grid(
            row=index // 9,
            column=index % 9,
            padx=3,
            pady=4
        )

        buttons[letter] = button

# ---------------- NEW GAME ----------------

def new_game():
    global word, category, guessed, wrong
    global game_over, round_number

    category = random.choice(list(WORDS.keys()))
    word = random.choice(WORDS[category])
    guessed = set()
    wrong = 0
    game_over = False
    round_number += 1

    category_label.config(text=f"Category: {category}")
    round_label.config(text=f"ROUND: {round_number}")
    hint_label.config(text="You have 6 chances. Good luck!")
    message_label.config(
        text="Choose a letter to begin!",
        fg=GREEN
    )

    create_keyboard()
    draw_hangman()
    update_word()

# ---------------- CONTROL BUTTONS ----------------

controls = tk.Frame(right, bg=CARD)
controls.pack(pady=20)

tk.Button(
    controls,
    text=" NEW GAME ",
    command=new_game,
    bg=ACCENT,
    fg=WHITE,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    padx=12,
    pady=10,
    cursor="hand2"
).pack(side="left", padx=5)

tk.Button(
    controls,
    text=" HINT ",
    command=lambda: hint_label.config(
        text=f"Hint: The word has {len(word)} letters."
    ) if not game_over else None,
    bg="#16A085",
    fg=WHITE,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    padx=12,
    pady=10,
    cursor="hand2"
).pack(side="left", padx=5)

tk.Button(
    controls,
    text=" RESET SCORE ",
    command=lambda: reset_score(),
    bg="#E67E22",
    fg=WHITE,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    padx=12,
    pady=10,
    cursor="hand2"
).pack(side="left", padx=5)

def reset_score():
    global score, round_number
    score = 0
    round_number = 0
    score_label.config(text="SCORE: 0")
    new_game()

# ---------------- PHYSICAL KEYBOARD SUPPORT ----------------

def physical_key(event):
    key = event.char.upper()
    if len(key) == 1 and key.isalpha():
        guess_letter(key)

root.bind("<Key>", physical_key)

# ---------------- START ----------------

new_game()
root.mainloop()
