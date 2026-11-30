# Connect 4 AI

Artificial Intelligence project featuring two competing search strategies:

- Monte Carlo Tree Search (MCTS)
- A* Search with heuristic evaluation

Developed in Python as part of an Artificial Intelligence course.

## Overview

This project explores the application of search algorithms and decision-making techniques in adversarial game environments.

The game allows a human player to compete against an AI agent using one of two approaches:

- Monte Carlo Tree Search (MCTS)
- A* Search with heuristic board evaluation

The objective of the project was to compare different AI strategies and analyze their effectiveness in Connect 4 gameplay.

---

## Features

✅ Complete Connect 4 game implementation

✅ Human vs AI gameplay

✅ Monte Carlo Tree Search (MCTS)

✅ A* Search with heuristic evaluation

✅ State-space representation

✅ Move validation

✅ Automatic win detection

✅ Performance statistics and execution time measurement

---

## Implemented Algorithms

### Monte Carlo Tree Search (MCTS)

The Monte Carlo Tree Search implementation follows the four classic phases:

1. Selection
2. Expansion
3. Simulation (Rollout)
4. Backpropagation

The algorithm repeatedly simulates random games and uses the results to estimate the most promising move.

#### Characteristics

- UCT (Upper Confidence Bound applied to Trees)
- Exploration / Exploitation balance
- Time-based search
- Statistical evaluation of moves

---

### A* Search

The A* implementation evaluates possible future board states using a custom heuristic function.

The heuristic assigns scores to board segments based on:

- Four aligned pieces
- Three aligned pieces
- Two aligned pieces
- Single pieces
- Threats created by the opponent

#### Example Evaluation Scores

| Pattern | Score |
|----------|--------:|
| 4 pieces aligned | ±512 |
| 3 pieces aligned | ±50 |
| 2 pieces aligned | ±10 |
| 1 piece aligned | ±1 |

The AI searches several layers ahead and chooses the move with the best evaluated outcome.

---

## Project Structure

```text
Connect4_FINAL/
│
├── Connect4 (code)/
│   ├── ConnectState.py
│   ├── astar.py
│   ├── mcts.py
│   ├── meta.py
│   └── main.py
│
├── Connect4.ipynb
├── Connect4.html
└── README.md
```

---

## Technologies Used

- Python
- Object-Oriented Programming
- Artificial Intelligence
- Monte Carlo Tree Search
- A* Search
- Heuristic Evaluation Functions
- Jupyter Notebook

---

## Running the Project

Clone the repository:

```bash
git clone https://github.com/nmartins06/connect4-ai.git
```

Navigate to the project directory:

```bash
cd connect4-ai
```

Run the game:

```bash
py main.py
```

or

```bash
python main.py
```

---

## Gameplay

When launching the application, the user can choose which AI strategy to play against:

```text
1. A*
2. MCTS
```

The game then alternates between human and AI moves until a winner is determined.

---

## Educational Objectives

This project demonstrates practical applications of:

- Adversarial Search
- Game AI
- Tree Search Algorithms
- Heuristic Design
- Monte Carlo Methods
- Decision Making Under Uncertainty

---

## Author

**Nuno Martins**

GitHub: https://github.com/nmartins06

---
