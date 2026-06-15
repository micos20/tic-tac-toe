"""AI Opponent module — selects the computer's move per difficulty.

Depends only on Board and Rules (never the CLI), matching the Logical Design and
NFU-5. ``easy`` plays a uniformly random legal move; ``hard`` plays an optimal
minimax move and therefore never loses (FUN-20).

# @relation(NFU-5, scope=file)
"""

from __future__ import annotations

import random
from typing import Optional

from . import board as board_module
from . import rules
from .board import Board

EASY = "easy"
HARD = "hard"

_OTHER = {"X": "O", "O": "X"}


def select_move(board: Board, mark: str, difficulty: str, rng: Optional[random.Random] = None) -> int:
    """Select the computer's move for ``mark`` per ``difficulty`` (F-18).

    Dispatches to the random strategy (easy) or the minimax strategy (hard). The
    returned cell is always empty.

    @relation(FUN-18, scope=function)
    """
    if difficulty == HARD:
        return _minimax_move(board, mark)
    return _random_move(board, rng)


def _random_move(board: Board, rng: Optional[random.Random] = None) -> int:
    """Pick a uniformly random empty cell (easy mode, F-19; reuses Board F-14).

    @relation(FUN-19, scope=function)
    """
    chooser = rng or random
    return chooser.choice(board_module.empty_cells(board))


def _minimax_move(board: Board, mark: str) -> int:
    """Return an optimal move for ``mark`` via minimax (hard mode, F-20, NFU-4).

    Enumerates empty cells (Board F-14), simulates each on a board copy (Board
    F-12), and scores terminal positions with the Rules win/draw checks
    (F-16/F-17). The tic-tac-toe tree is tiny, so exhaustive search returns well
    within the NFU-4 one-second bound.

    @relation(FUN-20, scope=function)
    """
    best_score = None
    best_move = None
    for index in board_module.empty_cells(board):
        score = _score(board_module.with_mark(board, index, mark), mark, _OTHER[mark])
        if best_score is None or score > best_score:
            best_score, best_move = score, index
    return best_move


def _score(board: Board, me: str, to_move: str) -> int:
    """Minimax value of ``board`` for player ``me`` with ``to_move`` to act.

    +1 = ``me`` wins, -1 = ``me`` loses, 0 = draw. Optimal play by both sides.
    """
    win = rules.winner(board)
    if win is not None:
        return 1 if win == me else -1
    empties = board_module.empty_cells(board)
    if not empties:
        return 0  # draw

    scores = [
        _score(board_module.with_mark(board, index, to_move), me, _OTHER[to_move])
        for index in empties
    ]
    # The side to move maximises its own outcome: if it's me, take the best
    # score; if it's the opponent, they pick the move worst for me.
    return max(scores) if to_move == me else min(scores)
