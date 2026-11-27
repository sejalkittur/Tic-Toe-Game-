
import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("Tic Tac Toe Game")
root.geometry("400x520")
root.configure(bg="#20243A")
root.resizable(False, False)

# Game variables
current_player = "X"
board = [""] * 9
buttons = []
score_x = 0
score_o = 0

# Title
title = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 24, "bold"),
    bg="#20243A",
    fg="white"
)
title.pack(pady=15)

# Player turn
turn_label = tk.Label(
    root,
    text="Player X's Turn",
    font=("Arial", 16, "bold"),
    bg="#20243A",
    fg="#FFD166"
)
turn_label.pack(pady=10)

# Scoreboard
score_label = tk.Label(
    root,
    text="X: 0       O: 0",
    font=("Arial", 14),
    bg="#20243A",
    fg="white"
)
score_label.pack(pady=5)

# Game board frame
frame = tk.Frame(root, bg="#20243A")
frame.pack(pady=15)


# Check winner
def check_winner():

    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] != "":
            return (a, b, c)

    return None


# Button click function
def button_click(index):

    global current_player, score_x, score_o

    if board[index] != "":
        return

    board[index] = current_player
    buttons[index].config(
        text=current_player,
        fg="#FFD166" if current_player == "X" else "#6CCFF6",
        state="disabled"
    )

    winner = check_winner()

    if winner:
        for i in winner:
            buttons[i].config(bg="#36A269")

        if current_player == "X":
            score_x += 1
        else:
            score_o += 1

        score_label.config(text=f"X: {score_x}       O: {score_o}")
        turn_label.config(text=f"Player {current_player} Wins!")

        messagebox.showinfo("Game Over", f"Player {current_player} Wins!")
        disable_buttons()
        return

    if "" not in board:
        turn_label.config(text="It's a Draw!")
        messagebox.showinfo("Game Over", "It's a Draw!")
        return

    # Switch player
    current_player = "O" if current_player == "X" else "X"
    turn_label.config(text=f"Player {current_player}'s Turn")


# Disable all buttons
def disable_buttons():
    for button in buttons:
        button.config(state="disabled")


# Restart game
def restart_game():

    global current_player, board

    current_player = "X"
    board = [""] * 9

    turn_label.config(text="Player X's Turn")

    for button in buttons:
        button.config(
            text="",
            state="normal",
            bg="#343A56"
        )


# Create 9 buttons
for i in range(9):

    button = tk.Button(
        frame,
        text="",
        font=("Arial", 25, "bold"),
        width=5,
        height=2,
        bg="#343A56",
        fg="white",
        activebackground="#505A80",
        command=lambda i=i: button_click(i)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=5,
        pady=5
    )

    buttons.append(button)


# Restart button
restart_button = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 13, "bold"),
    bg="#FFD166",
    fg="#20243A",
    width=18,
    command=restart_game
)
restart_button.pack(pady=20)


# Run application
root.mainloop()
