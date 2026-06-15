"""Board module — holds the 3x3 grid state.

A pure leaf in the Logical Design: it depends on no other application module and
performs no terminal I/O (NFU-5). The board is represented as a flat list of nine
cells indexed 0..8 in row-major order::

    0 | 1 | 2
   ---+---+---
    3 | 4 | 5
   ---+---+---
    6 | 7 | 8

Cells hold :data:`EMPTY`, ``"X"`` or ``"O"``.

# @relation(NFU-5, scope=file)
"""

from __future__ import annotations

from typing import List

EMPTY = " "
SIZE = 3
CELL_COUNT = SIZE * SIZE

Board = List[str]


def new_board() -> Board:
    """Create a fresh board with nine empty cells (F-11).

    @relation(FUN-11, scope=function)
    """
    return [EMPTY] * CELL_COUNT


def reset(board: Board) -> None:
    """Reset an existing board in place to the all-empty state (F-11).

    @relation(FUN-11, scope=function)
    """
    for i in range(CELL_COUNT):
        board[i] = EMPTY


def place(board: Board, index: int, mark: str) -> None:
    """Place ``mark`` into cell ``index`` in place, leaving other cells unchanged (F-12).

    @relation(FUN-12, scope=function)
    """
    board[index] = mark


def with_mark(board: Board, index: int, mark: str) -> Board:
    """Return a *copy* of ``board`` with ``mark`` placed at ``index`` (F-12).

    Used by the AI Opponent to simulate candidate moves without mutating the
    live board.

    @relation(FUN-12, scope=function)
    """
    copy = list(board)
    copy[index] = mark
    return copy


def cells(board: Board) -> Board:
    """Return a snapshot (copy) of the board's contents without mutating it (F-13).

    @relation(FUN-13, scope=function)
    """
    return list(board)


def empty_cells(board: Board) -> List[int]:
    """Return the indices of all currently empty cells (F-14).

    @relation(FUN-14, scope=function)
    """
    return [i for i, cell in enumerate(board) if cell == EMPTY]
