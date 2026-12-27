# 🎯 Number Guessing Game (Python)

A simple **Number Guessing Game** developed using Python. The computer randomly selects a number between 1 and 100, and the player has to guess the correct number.

## 📌 About the Project

This project is designed for beginners to understand basic Python programming concepts through a fun guessing game.

The computer gives hints after every guess:
- **Guess Lower:** When the entered number is greater than the computer's number.
- **Guess Higher:** When the entered number is smaller than the computer's number.
- **Congratulations:** When the player guesses the correct number.

The game also counts and displays the total number of attempts taken by the player.

## ✨ Features

- Computer generates a random number between 1 and 100.
- Player guesses the randomly generated number.
- Provides higher and lower hints.
- Counts the number of attempts.
- Displays a winning message when the correct number is guessed.
- Runs continuously until the player wins.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Module:** Random (Built-in Python Module)

## 📚 Python Concepts Used

- `random.randint()` – Generates a random number between 1 and 100.
- `while` loop – Repeats the game until the correct guess.
- `if`, `elif` – Checks the player's guess.
- `break` – Stops the loop when the player wins.
- Variables – Stores the computer's number, player's guess, and attempts.
- `input()` – Takes the player's guess.
- `int()` – Converts the input into an integer.

## 📥 How to Run the Project

**Step 1:** Clone the repository.

```bash
git clone YOUR_REPOSITORY_LINK
```

**Step 2:** Open the project folder.

```bash
cd YOUR_PROJECT_FOLDER
```

**Step 3:** Run the Python file.

```bash
python number_guessing_game.py
```

## 🎮 How to Play

1. Run the Python program.
2. Enter a number between 1 and 100.
3. Follow the computer's hints.
4. Guess higher or lower according to the hints.
5. Continue until you find the correct number.
6. The game displays your total attempts when you win.

## 💻 Sample Output

```text
guess the number from 1 to 100 :- 50
sorry guess higher !

guess the number from 1 to 100 :- 75
sorry guess lower !

guess the number from 1 to 100 :- 65
congratulation you win in 3 tries !
```

*Note: The sample output is illustrative. The computer generates a different random number each time.*

## 📂 Project Structure

```text
Number-Guessing-Game/
│
├── number_guessing_game.py
│
└── README.md
```

## 🚀 Future Improvements

- Add a maximum number of attempts.
- Add difficulty levels (Easy, Medium, Hard).
- Add input validation.
- Give the player an option to play again.
- Add a scoring system.

## 👨‍💻 Author

**Krish Agrawal**

GitHub: @KRISHAGRAWAL415
---

⭐ If you like this project, consider giving the repository a star!
