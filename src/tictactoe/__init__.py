"""Tic-Tac-Toe — a command-line human-vs-computer game.

A monolithic Python package whose modules mirror the five logical building blocks
of the architectural dossier:

* :mod:`tictactoe.board`           — Board (pure leaf: grid state)
* :mod:`tictactoe.rules`           — Rules (pure leaf: legality, win, draw)
* :mod:`tictactoe.ai_opponent`     — AI Opponent (random / minimax)
* :mod:`tictactoe.cli`             — CLI (all terminal I/O)
* :mod:`tictactoe.game_controller` — Game Controller (orchestrator + entry point)

plus :mod:`tictactoe.keyboard`, a cross-platform raw-keypress helper.
"""

__version__ = "1.0.0"
