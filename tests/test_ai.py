"""AI Opponent unit tests (FUN-18..FUN-20, NFU-4). Pure: no terminal I/O (NFU-5)."""

import random
import time

from tictactoe import ai_opponent as ai
from tictactoe import board as b
from tictactoe import rules

_OTHER = {"X": "O", "O": "X"}


def test_easy_move_is_always_empty():
    # FUN-19
    board = b.new_board()
    b.place(board, 0, "X")
    b.place(board, 1, "O")
    rng = random.Random(123)
    for _ in range(50):
        move = ai.select_move(board, "X", ai.EASY, rng)
        assert move in b.empty_cells(board)


def test_easy_move_is_approximately_uniform():
    # FUN-19: across many calls on one position, selection is ~uniform over empties.
    board = b.new_board()  # all 9 empty
    rng = random.Random(42)
    counts = {i: 0 for i in range(9)}
    trials = 9000
    for _ in range(trials):
        counts[ai.select_move(board, "X", ai.EASY, rng)] += 1
    expected = trials / 9
    for i in range(9):
        # Allow a generous 25% tolerance band around the expected frequency.
        assert abs(counts[i] - expected) < expected * 0.25


def test_select_move_dispatch_hard_targets_empty_cell():
    # FUN-18
    board = b.new_board()
    b.place(board, 4, "O")
    move = ai.select_move(board, "X", ai.HARD)
    assert move in b.empty_cells(board)


def _exhaustive_no_loss(board, ai_mark, to_move):
    """Recursively verify the hard AI never loses from this position.

    The AI always plays its minimax move; the opponent exhaustively tries every
    legal reply. Asserts no reachable terminal state is a win for the opponent.
    """
    win = rules.winner(board)
    if win is not None:
        assert win != _OTHER[ai_mark], "hard AI lost a game"
        return
    if not b.empty_cells(board):
        return  # draw — acceptable

    if to_move == ai_mark:
        move = ai.select_move(board, ai_mark, ai.HARD)
        _exhaustive_no_loss(b.with_mark(board, move, ai_mark), ai_mark, _OTHER[ai_mark])
    else:
        for move in b.empty_cells(board):
            _exhaustive_no_loss(b.with_mark(board, move, to_move), ai_mark, ai_mark)


def test_hard_never_loses_going_first():
    # FUN-20: AI plays X (moves first), opponent tries everything.
    _exhaustive_no_loss(b.new_board(), ai_mark="X", to_move="X")


def test_hard_never_loses_going_second():
    # FUN-20: AI plays O (moves second), opponent tries everything.
    _exhaustive_no_loss(b.new_board(), ai_mark="O", to_move="X")


def test_hard_takes_immediate_win():
    # FUN-20: with two in a row, the hard AI completes the line.
    board = [
        "X", "X", b.EMPTY,
        "O", "O", b.EMPTY,
        b.EMPTY, b.EMPTY, b.EMPTY,
    ]
    assert ai.select_move(board, "X", ai.HARD) == 2


def test_hard_blocks_opponent_win():
    # FUN-20: the hard AI blocks the opponent's imminent win.
    board = [
        "O", "O", b.EMPTY,
        "X", b.EMPTY, b.EMPTY,
        b.EMPTY, b.EMPTY, b.EMPTY,
    ]
    assert ai.select_move(board, "X", ai.HARD) == 2


def test_hard_move_latency_under_one_second():
    # NFU-4: worst case is the empty board.
    start = time.perf_counter()
    ai.select_move(b.new_board(), "X", ai.HARD)
    elapsed = time.perf_counter() - start
    assert elapsed < 1.0
