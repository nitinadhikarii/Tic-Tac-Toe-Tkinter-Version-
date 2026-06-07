# Tic Tac Toe GUI 🎮

A graphical Tic Tac Toe game built in Python using tkinter. Two players can enter their names and symbols and play on a clean, interactive board.

---

## Preview

1. Side panel for player input
2. 3x3 interactive game board
3. Color coded symbols — each player gets their own color
4. Win and draw detection with popups

---

## How to Run

Make sure you have Python 3 installed. tkinter comes built into Python so no extra installs needed.

```bash
python tic_tac_toe.py
```

---

## How to Play

1. Enter player 1 name and symbol (e.g. `nitin,x`)
2. Enter player 2 name and symbol (e.g. `grace,o`)
3. Press **Start**
4. Take turns clicking cells on the board
5. First to get 3 in a row wins!

---

## Features

1. GUI built with tkinter
2. Player name and symbol input via side panel
3. Color coded symbols per player
4. Win detection for rows, columns, and diagonals
5. Draw detection when board is full
6. Invalid click guard before game starts
7. Board locks after game ends

---

## Project Structure

```
tic-tac-toe-gui/
├── tic_tac_toe.py
└── README.md
```

---

## What I Learned

- tkinter basics — windows, frames, buttons, labels, entry fields
- Event-driven programming vs CLI loop-based logic
- `grid` and `pack` layout managers
- `grid_propagate` and `pack_propagate` for fixed sizing
- `messagebox` for popups
- `global` variables across functions
- `disabledforeground` for button color when disabled
- `lambda` with default arguments in loops

---

## Also Available

CLI version (human vs human + human vs computer): [tic-tac-toe-cli](https://github.com/nitinadhikarii/Tic-Tac-Toe)

---

