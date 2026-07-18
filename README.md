# Tic Tac Toe with Minimax AI

A terminal based Tic Tac Toe game where you play against an AI that uses the Minimax algorithm to decide its moves. Built purely in Python with no external libraries needed, just run it and play.

The AI does not guess or play randomly. It actually thinks through every possible outcome of the game and picks the move that gives it the best result. On hard mode, it is genuinely unbeatable. On easy or medium, the search depth is capped so it makes mistakes, giving you a real chance to win.

---

## How to Run

Make sure you have Python 3 installed. Then just run:

```bash
python main.py
```

No pip installs, no virtual environments, nothing extra required.

---

## Project Structure

```
tictactoe/
    main.py      the entry point, runs the game loop
    game.py      the board and all game logic
    ai.py        the minimax algorithm
    display.py   everything printed to the terminal and user input
```

Each file has one job and one job only. The idea was to keep things clean and readable rather than jamming everything into a single script.

---

## What is Minimax

Minimax is a decision making algorithm from game theory. It is used in two player zero sum games, meaning one player wins and the other loses, there is no shared outcome.

The algorithm works by building a tree of every possible move from the current board state. It then scores each outcome. A win for the AI is a positive score, a win for the player is a negative score, and a draw is zero.

The AI (the maximizing player) tries to reach the highest possible score. The human player (the minimizing player) is assumed to always make the best move against the AI, so the algorithm accounts for that too. It keeps alternating between the two perspectives until it finds the move that is best no matter what the opponent does.

The score is also adjusted by depth. A win in fewer moves scores higher than a win that takes longer. This makes the AI prefer quick victories and avoid unnecessary delays.

---

## Difficulty Levels

Easy caps the search at 2 moves ahead so the AI misses a lot.

Medium goes 4 moves deep which is enough to catch most obvious plays but it still has blind spots.

Hard removes the cap entirely and the AI evaluates every single possible game state. On a 3x3 board this is fast enough to feel instant. At this level the best you can hope for is a draw.

---

## Game Theory Background

Tic Tac Toe is a solved game. With perfect play from both sides it always ends in a draw. The minimax algorithm essentially encodes that perfect play. The interesting part is watching what happens when you deliberately limit how far ahead it looks (the depth limit), which is what the easy and medium modes do. You are essentially giving the AI a shorter memory and that is where its mistakes come from.

---

## Why No Libraries

The whole point of this project was to implement the algorithm from scratch so you can actually see how it works. There is no numpy, no game engine, no AI framework. Just Python lists, recursion, and some terminal output. Every line of logic is visible and readable.

---

## Author Notes

This was built as part of a project exploring game theory and decision making AI. The minimax implementation in ai.py is intentionally kept simple so it is easy to trace through by hand if you want to understand what is happening at each step. Start from `get_best_move` and follow the recursion down.
