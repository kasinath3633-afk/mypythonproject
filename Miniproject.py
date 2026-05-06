import tkinter as tk
import random
import time
import json
import os

root = tk.Tk()
root.title("Memory Match Game 🧠")
root.configure(bg="#111")
root.resizable(True, True)

all_symbols = [
    '🍎', '🍌', '🍇', '🍓', '🍒', '🍉', '🍍', '🥭', '🍋', '🥝', '🍑', '🍈',
    '🍊', '🍐', '🍏', '🍅', '🥥', '🍆', '🥦', '🥕', '🌽', '🍄', '🍔', '🍕',
    '🍟', '🌭', '🥪', '🍝', '🍰', '🍩', '🍪', '🧁', '🍫', '🍬', '🍭', '🍿',
    '🥨', '🥯', '🥗', '🥘', '🍲', '🍛', '🍣', '🍤', '🍙', '🍚', '🍱', '🍜'
]

level = 1
max_level = 3
buttons = []
cards = []
flipped = []
matched = set()
moves = 0
start_time = 0
timer_running = False
leaderboard = {}

LEADERBOARD_FILE = "leaderboard.json"

def load_leaderboard():
    global leaderboard
    if os.path.exists(LEADERBOARD_FILE):
        try:
            with open(LEADERBOARD_FILE, "r") as f:
                leaderboard = json.load(f)
                leaderboard = {int(k): tuple(v) for k, v in leaderboard.items()}
        except (json.JSONDecodeError, ValueError):
            leaderboard = {}
    else:
        leaderboard = {}

def save_leaderboard():
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump(leaderboard, f, indent=4)

label_level = tk.Label(root, text=f"Level: {level}", font=("Arial", 16, "bold"), bg="#111", fg="white")
label_level.pack(pady=5)
label_timer = tk.Label(root, text="Time: 0s", font=("Arial", 14), bg="#111", fg="#0f0")
label_timer.pack()
label_moves = tk.Label(root, text="Moves: 0", font=("Arial", 14), bg="#111", fg="#0ff")
label_moves.pack(pady=5)
leaderboard_label = tk.Label(root, text="🏆 Leaderboard:\n", font=("Arial", 12), bg="#111", fg="white", justify="left")
leaderboard_label.pack(pady=10)

game_frame = tk.Frame(root, bg="#111")
game_frame.pack(expand=True)

def update_timer():
    global timer_running
    if timer_running:
        elapsed = int(time.time() - start_time)
        label_timer.config(text=f"Time: {elapsed}s")
        root.after(1000, update_timer)

def display_leaderboard():
    text = "🏆 Leaderboard:\n"
    for lvl in range(1, max_level + 1):
        if lvl in leaderboard:
            t, m = leaderboard[lvl]
            text += f"Level {lvl}: {t}s, {m} moves\n"
        else:
            text += f"Level {lvl}: ---\n"
    leaderboard_label.config(text=text)

def create_board():
    global buttons, cards, flipped, matched, moves, start_time, timer_running
    for widget in game_frame.winfo_children():
        widget.destroy()
    flipped.clear()
    matched.clear()
    moves = 0
    label_moves.config(text="Moves: 0")

    grid_sizes = [2, 4, 6]
    grid_size = grid_sizes[level - 1]
    num_pairs = (grid_size * grid_size) // 2

    chosen = random.sample(all_symbols, num_pairs)
    cards = chosen * 2
    random.shuffle(cards)
    buttons.clear()

    if grid_size == 2:
        btn_size, font_size = (8, 24)
    elif grid_size == 4:
        btn_size, font_size = (6, 20)
    else:
        btn_size, font_size = (4, 16)

    for i, symbol in enumerate(cards):
        btn = tk.Button(game_frame, text="?", font=("Arial", font_size, "bold"), width=btn_size, height=2,
                        bg="#222", fg="white", command=lambda i=i: flip_card(i))
        btn.grid(row=i // grid_size, column=i % grid_size, padx=3, pady=3)
        buttons.append(btn)

    start_time = time.time()
    timer_running = True
    update_timer()

    cell = 80 if grid_size <= 4 else 60
    window_width = grid_size * cell
    window_height = grid_size * cell + 250
    root.geometry(f"{window_width}x{window_height}")

def flip_card(i):
    global flipped, moves
    if i in matched or i in flipped:
        return
    if len(flipped) >= 2:
        return
    buttons[i].config(text=cards[i], bg="#444")
    flipped.append(i)
    if len(flipped) == 2:
        moves += 1
        label_moves.config(text=f"Moves: {moves}")
        root.after(700, check_match)

def check_match():
    global flipped, matched, timer_running
    if len(flipped) != 2:
        flipped.clear()
        return
    i, j = flipped
    if cards[i] == cards[j]:
        matched.update([i, j])
        buttons[i].config(bg="#0a0")
        buttons[j].config(bg="#0a0")
    else:
        buttons[i].config(text="?", bg="#222")
        buttons[j].config(text="?", bg="#222")
    flipped.clear()
    if len(matched) == len(cards):
        timer_running = False
        elapsed_time = int(time.time() - start_time)
        if level not in leaderboard or elapsed_time < leaderboard[level][0] or \
           (elapsed_time == leaderboard[level][0] and moves < leaderboard[level][1]):
            leaderboard[level] = (elapsed_time, moves)
            save_leaderboard()
        display_leaderboard()
        label_moves.config(text=f"🎉 Level {level} complete in {moves} moves ({elapsed_time}s)")
        root.after(2000, auto_next_level)

def auto_next_level():
    global level
    if level < max_level:
        level += 1
        label_level.config(text=f"Level: {level}")
        create_board()
    else:
        label_level.config(text="🏁 Game Over")
        label_moves.config(text="🎉 All levels complete!")

load_leaderboard()
display_leaderboard()
create_board()
root.mainloop()
