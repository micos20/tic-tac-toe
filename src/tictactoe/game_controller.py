"""Game Controller module — orchestrates a full game session.

The hub of the Logical Design: it drives the CLI (presentation/I-O) and the pure
domain core (Board, Rules, AI Opponent). It owns the replay loop, per-game setup,
the random starting-side choice, and the turn loop.
"""

from __future__ import annotations

import random
from typing import Optional

from . import ai_opponent
from . import board as board_module
from . import cli
from . import rules

HUMAN = "human"
COMPUTER = "computer"


def setup_game(rng: Optional[random.Random] = None):
    """Initialise a fresh game and choose the starting side at random (F-2, F-3).

    Returns ``(board, human_mark, computer_mark)``. The side that takes the first
    turn plays X; X always moves first, so the starting side is whichever was
    assigned X. Selection is uniform over {human, computer} (FUN-3).

    @relation(FUN-2, scope=function)
    @relation(FUN-3, scope=function)
    """
    chooser = rng or random
    board = board_module.new_board()  # F-11: nine empty cells, no residual state
    starter = chooser.choice([HUMAN, COMPUTER])
    if starter == HUMAN:
        return board, "X", "O"
    return board, "O", "X"


def play_game(difficulty: str, rng: Optional[random.Random] = None) -> None:
    """Run one game's turn loop from setup to result announcement (F-4).

    Alternates turns starting with X, obtaining each move from the CLI (human) or
    the AI Opponent (computer), validating it via the Rules legality check (F-15),
    applying it via Board, re-rendering, and stopping at the first win or draw.

    @relation(FUN-4, scope=function)
    """
    board, human_mark, computer_mark = setup_game(rng)
    active = "X"  # X always moves first

    cli.show_board(board)
    while True:
        if active == human_mark:
            move = cli.read_move(board)
        else:
            move = ai_opponent.select_move(board, active, difficulty, rng)

        # Defensive: every move source should already yield a legal cell (F-15).
        if not rules.is_legal(board, move):
            continue

        board_module.place(board, move, active)  # F-12
        cli.show_board(board)

        win = rules.winner(board)  # F-16
        if win is not None:
            cli.announce(cli.HUMAN_WIN if win == human_mark else cli.COMPUTER_WIN)
            return
        if rules.is_draw(board):  # F-17
            cli.announce(cli.DRAW)
            return

        active = computer_mark if active == human_mark else human_mark  # switch sides


def main() -> None:
    """Console entry point: run game sessions until the player declines (F-1, F-5, INT-1).

    Wraps each game in an outer replay loop. Difficulty is re-selected for every
    game. Ctrl+C (KeyboardInterrupt) exits cleanly at any prompt (INT-2).

    @relation(FUN-1, scope=function)
    @relation(FUN-5, scope=function)
    @relation(INT-1, scope=function)
    """
    try:
        while True:
            difficulty = cli.prompt_difficulty()
            play_game(difficulty)
            if not cli.prompt_replay():
                break
    except (KeyboardInterrupt, EOFError):
        print()  # leave the cursor on a fresh line
    print("Thanks for playing!")


if __name__ == "__main__":  # pragma: no cover
    main()
