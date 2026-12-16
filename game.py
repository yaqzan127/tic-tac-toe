from pyscript import document, when
import random

WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)]

board = [""] * 9
player = "X"
game_over = False
vs_computer = True
scores = {"X": 0, "O": 0, "Draws": 0}

def cell(spot):
    return document.getElementById(str(spot))

def show_message(text):
    document.getElementById("message").innerText = text

def name(mark):
    if not vs_computer:
        return "Player " + mark
    if mark == "X":
        return "You"
    return "Computer"

def show_score():
    text = name("X") + ": " + str(scores["X"])
    text += " | " + name("O") + ": " + str(scores["O"])
    text += " | Draws: " + str(scores["Draws"])
    document.getElementById("score").innerText = text

def place(spot, mark):
    board[spot] = mark
    cell(spot).innerText = mark

def winning_line(mark):
    for a, b, c in WINS:
        if board[a] == mark and board[b] == mark and board[c] == mark:
            return (a, b, c)
    return None

def empty_spots():
    spots = []
    for i in range(9):
        if board[i] == "":
            spots.append(i)
    return spots

def finishing_spot(mark):
    for spot in empty_spots():
        board[spot] = mark          # try the move
        line = winning_line(mark)
        board[spot] = ""            # undo it
        if line:
            return spot
    return None

def computer_spot():
    spot = finishing_spot("O")      # 1. win if possible
    if spot is None:
        spot = finishing_spot("X")  # 2. block the player
    if spot is None:
        spot = random.choice(empty_spots())  # 3. pick any
    return spot

def check_end(mark):
    global game_over
    line = winning_line(mark)

    if line:
        for spot in line:
            cell(spot).style.background = "#ffd166"
        scores[mark] += 1
        show_message("Winner: " + name(mark))
    elif not empty_spots():
        scores["Draws"] += 1
        show_message("It's a draw!")
    else:
        return False

    game_over = True
    show_score()
    return True

def new_board():
    global player, game_over
    for i in range(9):
        board[i] = ""
        cell(i).innerText = ""
        cell(i).style.background = ""
    player = "X"
    game_over = False
    show_message(name("X") + " to move (X)")

@when("click", ".cell")
def make_move(event):
    global player
    spot = int(event.target.id)

    if game_over or board[spot] != "":
        return

    place(spot, player)
    if check_end(player):
        return

    if vs_computer:
        place(computer_spot(), "O")
        check_end("O")
    else:
        if player == "X":
            player = "O"
        else:
            player = "X"
        show_message(name(player) + " to move (" + player + ")")

@when("click", "#restart")
def restart(event):
    new_board()

@when("click", "#mode")
def change_mode(event):
    global vs_computer
    vs_computer = not vs_computer
    for key in scores:
        scores[key] = 0

    if vs_computer:
        event.target.innerText = "Switch to 2 players"
    else:
        event.target.innerText = "Switch to computer"

    show_score()
    new_board()

show_score()
new_board()
