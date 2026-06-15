"""CLI module — all terminal input and output.

The only module that touches the terminal: it prompts for difficulty and replay,
renders the board, and runs the interactive cursor-input loop for a human move.
The pure modules (Board, Rules, AI Opponent) never import this module (NFU-5).
"""

from __future__ import annotations

import sys
from typing import List, Optional

from . import keyboard
from .board import EMPTY, SIZE, Board

# Difficulty options offered at the prompt (F-6).
EASY = "easy"
HARD = "hard"

# Outcomes the Controller derives and asks us to announce (F-9).
HUMAN_WIN = "human"
COMPUTER_WIN = "computer"
DRAW = "draw"

_PLACEHOLDER = "."  # shown for an empty cell
_REVERSE = "\x1b[7m"
_RESET = "\x1b[0m"


def prompt_difficulty(input_fn=input, output_fn=print) -> str:
    """Prompt for and read the difficulty, re-prompting on invalid input (F-6).

    Accepts ``easy``/``hard`` (and the shortcuts ``e``/``h``), case-insensitively.

    @relation(FUN-6, scope=function)
    """
    while True:
        answer = input_fn("Choose difficulty - (e)asy or (h)ard: ").strip().lower()
        if answer in (EASY, "e"):
            return EASY
        if answer in (HARD, "h"):
            return HARD
        output_fn("Please enter 'easy' or 'hard'.")


def render(board: Board, cursor: Optional[int] = None) -> str:
    """Format the board as a 3x3 text grid (F-7, INT-3).

    Played cells show ``X``/``O``, empty cells show a placeholder, columns are
    separated by ``|`` and rows by a ``---+---+---`` rule. When ``cursor`` is
    given, exactly that cell is bracketed (e.g. ``[X]``) and rendered in reverse
    video where supported, visually distinguishing it from every other cell
    (F-7.1, F-23).

    @relation(FUN-7, scope=function)
    @relation(FUN-7.1, scope=function)
    @relation(INT-3, scope=function)
    """
    cells: List[str] = []
    for i, value in enumerate(board):
        glyph = value if value != EMPTY else _PLACEHOLDER
        if i == cursor:
            cells.append(f"{_REVERSE}[{glyph}]{_RESET}")
        else:
            cells.append(f" {glyph} ")

    rows = []
    for r in range(SIZE):
        row_cells = cells[r * SIZE:(r + 1) * SIZE]
        rows.append("|".join(row_cells))
    separator = "+".join(["---"] * SIZE)
    return ("\n" + separator + "\n").join(rows)


def move_cursor(cursor: int, key: str) -> int:
    """Return the new cursor index after an arrow ``key``, clamped at edges (F-8.1).

    A move that would leave the 3x3 grid is ignored and the cursor is unchanged.

    @relation(FUN-8.1, scope=function)
    """
    row, col = divmod(cursor, SIZE)
    if key == keyboard.UP:
        row = max(0, row - 1)
    elif key == keyboard.DOWN:
        row = min(SIZE - 1, row + 1)
    elif key == keyboard.LEFT:
        col = max(0, col - 1)
    elif key == keyboard.RIGHT:
        col = min(SIZE - 1, col + 1)
    return row * SIZE + col


def read_move(board: Board, read_key_fn=keyboard.read_key, output_fn=None) -> int:
    """Run the interactive cursor-input loop and return the confirmed cell (F-8).

    Renders the board with a highlighted cursor, reads single keypresses, moves
    the cursor with the arrow keys (F-21) and confirms the highlighted cell with
    the spacebar (F-22). Pressing space on an occupied cell is ignored; only a
    legal (empty) confirmed cell ends the loop and is returned (F-8.2).

    @relation(FUN-8, scope=function)
    @relation(FUN-8.2, scope=function)
    @relation(INT-2, scope=function)
    """
    out = output_fn if output_fn is not None else _draw
    # Start the cursor on the first empty cell so confirmation is immediately valid.
    # CLI reads only the board it was handed (via the shared EMPTY sentinel) and
    # never calls into the Board module — keeping CLI outbound coupling at 0.
    cursor = next((i for i, cell in enumerate(board) if cell == EMPTY), 0)

    out(render(board, cursor))
    while True:
        key = read_key_fn()
        if key in (keyboard.UP, keyboard.DOWN, keyboard.LEFT, keyboard.RIGHT):
            cursor = move_cursor(cursor, key)
            out(render(board, cursor))
        elif key == keyboard.SPACE:
            if board[cursor] == EMPTY:
                return cursor
            # Occupied cell: ignore and keep navigating.


def announce(outcome: str, output_fn=print) -> None:
    """Print exactly one outcome message matching the game result (F-9).

    @relation(FUN-9, scope=function)
    """
    message = {
        HUMAN_WIN: "You win!",
        COMPUTER_WIN: "Computer wins!",
        DRAW: "It's a draw!",
    }[outcome]
    output_fn(message)


def prompt_replay(input_fn=input, output_fn=print) -> bool:
    """Ask whether to play again; return the decision, re-prompting on bad input (F-10).

    @relation(FUN-10, scope=function)
    """
    while True:
        answer = input_fn("Play again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        output_fn("Please answer 'y' or 'n'.")


def show_board(board: Board, output_fn=print) -> None:
    """Render the board with no cursor (used between turns / after moves) (F-7)."""
    output_fn(render(board))


def _draw(text: str) -> None:
    """Clear the screen and draw ``text`` (synchronous redraw for NFU-3)."""
    sys.stdout.write("\x1b[2J\x1b[H")
    sys.stdout.write(text + "\n")
    sys.stdout.flush()
