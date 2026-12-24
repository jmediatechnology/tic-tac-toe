# Tic-Tac-Toe

[![tests](https://github.com/jmediatechnology/tic-tac-toe/actions/workflows/tests.yaml/badge.svg)](https://github.com/jmediatechnology/tic-tac-toe/actions/workflows/tests.yaml)

After 12+ years of PHP (Symfony) and JavaScript/TypeScript, I built this game to learn Python.

Tic-Tac-Toe grew over several versions, from a first working script to a tested, refactored project 
with 100% test coverage and a rule-based computer opponent.

## Features

- Game types: Human vs Computer (default) and Human vs Human
- Difficulty levels: easy (random moves) and hard (rule-based AI)
- Manual Player names
- Manual Character choice of 'X' or 'O'  
- Winner starts the next round
- Statistics for each session, shown as an ASCII table when game quits

## How the computer plays

Easy mode picks random moves. 
Hard mode follows fixed rules: it takes a winning move when it has one, otherwise blocks yours, 
and falls back to a random move when no rule applies.

Known limitation: hard mode can still be beaten with a fork (two threats at once).
Fork defense or minimax is the next step.

See in `src/ml/ComputerPlayer` method `get_smart_key`. 

## How to run (with Docker)

```
docker build -t tictactoe . 
docker run -it --rm --name tictactoe-running tictactoe  
```

## How to run (without Docker)

```
python TicTacToe.py 
python3 TicTacToe.py 
```

## Test

First navigate to project dir. 

```
pytest tests/
pytest tests/ml/test_computer_player.py
```

## Coverage 

Create coverage report:
```
coverage run -m pytest tests/
```
View coverage report:
```
coverage report -m
```

## Licence

My own code is licensed under the MIT Licence (see `LICENSE`).

`third_party/spronck/pcinput.py` and the modified `src/input/getLetter.py` are by Pieter Spronck 
and licensed under CC BY-NC 3.0 (https://creativecommons.org/licenses/by-nc/3.0/).
