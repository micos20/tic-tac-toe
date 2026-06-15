"""Rules module — judges legality, wins and draws on a board passed to it.

A pure leaf in the Logical Design: it depends on no other application module and
performs no terminal I/O (NFU-5). Every function receives the board and never
mutates it.

# @relation(NFU-5, scope=file)
"""

from __future__ import annotations

from typing import Optional

from .board import EMPTY, CELL_COUNT, Board

# The eight winning lines: three rows, three columns, two diagonals.
WIN_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def is_legal(board: Board, index: int) -> bool:
    """Return ``True`` iff ``index`` is in range and the cell is empty (F-15).

    @relation(FUN-15, scope=function)
    """
    if not isinstance(index, int) or index < 0 or index >= CELL_COUNT:
        return False
    return board[index] == EMPTY


def winner(board: Board) -> Optional[str]:
    """Return the winning side (``"X"``/``"O"``) or ``None`` if no line is complete (F-16).

    @relation(FUN-16, scope=function)
    """
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board: Board) -> bool:
    """Return ``True`` iff the board is full and nobody has won (F-17).

    @relation(FUN-17, scope=function)
    """
    return winner(board) is None and EMPTY not in board
