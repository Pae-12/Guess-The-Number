# Number Guessing Game #

This simple project is the solution to the beginner [Python project](https://roadmap.sh/projects/number-guessing-game) from roadmap.sh by Pae-12.
## Introduction ##

Guess the Secret Number Game is a simple Python command-line game where the player tries to guess a randomly generated number between 1 and 100. The player selects a difficulty level, which determines the number of chances available. Helpful hints guide the player after each incorrect guess.

This project is ideal for beginners learning Python basics such as loops, functions, conditionals, and user input.

## Table of Contents ##

- Installation

- Usage

- Features

- Game Rules

- Difficulty Levels

- Dependencies

- Code Structure

- Example Gameplay

- Troubleshooting

- Contributors

- License

## Installation ##

1. Make sure you have Python 3.x installed.

2. Clone this repository or download the file:

` git clone <repository-url> `


3. Navigate to the project directory:

` cd guess-the-number-game `

## Usage ##

Run the game using:

` python number\ game.py `


Follow the on-screen instructions to:

1. Choose a difficulty level

2. Enter your guesses

3. Decide whether to play another round

## Features ##

+ 🎲 Random number generation (1–100)

+ 🧠 Three difficulty levels

+ 📉 Hint system (“Go Higher” / “Go Lower”)

+ 🔁 Replay option after each round

+ 🏆 Win/Loss feedback with number of attempts used

## Game Rules ##

* The secret number is randomly generated at the start of the game.

* You must guess the number within the allowed number of chances.

* After each incorrect guess, a hint is provided.
  
* The game ends when:

  - You guess the correct number, or

  - You run out of chances

## Difficulty Levels ##
Level	Chances
Easy	7
Medium	5
Difficult	3
Dependencies

This project uses only Python’s built-in standard library:

* ` random `

No external packages are required.

## Code Structure ##

+ `welcome_message()`
Displays the game title and difficulty options.

+ `main_game(chances, chances_used, guess)`
Handles the core game loop, user guesses, hints, and win/loss logic.

+ ** Main Loop **
Allows the player to replay the game until they choose to quit.
```
Example Gameplay
G U E S S   T H E   S E C R E T   N U M B E R    G A M E
Figure out the secret number from 1 to 100 before you run out of chances!

Which level do you choose to play? (Easy, Medium, Difficult): easy
What's your guess? (1-100): 50
Incorrect! Go Higher

What's your guess? (1-100): 75
You won! The number was 75. You guessed it in 2 tries
```

## Troubleshooting ##

+ ** ValueError when guessing: **
Ensure you only enter numeric values between 1 and 100.

+ ** Game doesn’t restart: **
Enter `Y` exactly (uppercase) when asked to play another round.

## Contributors ##

** Original Author: ** Pae-12

Contributions and improvements are welcome!

## License ##

This project is released under the MIT License.
Feel free to use, modify, and distribute it for learning or personal projects.
