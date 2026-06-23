# Quiz Game

A simple command-line quiz game built with Python. Players answer True/False questions related to computer science and programming concepts. The game keeps track of the score and displays the final result after all questions have been answered.

## Features

* Multiple-choice True/False questions
* Score tracking
* Object-oriented design using classes
* Questions stored separately from the game logic
* ASCII art displayed at the start of the game
* Ability to exit the quiz at any time using `off`

## Files

* `main.py` – Main program that creates and runs the quiz.
* `question.py` – Defines the `Question` class.
* `question_brain.py` – Handles question flow and score tracking.
* `data.py` – Contains the quiz questions and answers.
* `art.py` – Contains the ASCII art logo.

## Requirements

* Python 3.x

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/yourusername/Quiz-Game.git
```

2. Move to the project directory:

```bash
cd Quiz-Game
```

3. Run the program:

```bash
python main.py
```

## Gameplay

1. The game displays a series of True/False questions.
2. Enter `True` or `False` as your answer.
3. Your score increases for each correct answer.
4. Enter `off` at any time to quit the quiz.
5. At the end, the final score is displayed.

## Example

```text
Q1. The HTML5 standard was published in 2014. (True/False): True
You got the right answer, your score is: 1

Q2. The first computer bug was formed by faulty wires. (True/False): False
You got the right answer, your score is: 2

...

This Quiz ended
The final score is: 8/10
```

## Concepts Used

* Classes and objects
* Modules and imports
* Lists and dictionaries
* Loops
* Conditional statements
* User input
* Object-oriented programming (OOP)

## Author

Vishnu K V
