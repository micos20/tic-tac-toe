"""Rules unit tests (FUN-15..FUN-17). Pure: no terminal I/O (NFU-5)."""

import pytest

from tictactoe import board as b
from tictactoe import rules
from tictactoe.rules import WIN_LINES


def _board_from(spec):
    """Build a board from a 9-char string ('X','O' or '.' for empty)."""
    return [c if c in ("X", "O") else b.EMPTY for c in spec]


def test_is_legal_in_range_empty():
    # FUN-15
    board = b.new_board()
    assert rules.is_legal(board, 0) is True
    assert rules.is_legal(board, 8) is True


@pytest.mark.parametrize("index", [-1, 9, 100])
def test_is_legal_out_of_range(index):
    # FUN-15
    assert rules.is_legal(b.new_board(), index) is False


def test_is_legal_occupied_cell():
    # FUN-15
    board = b.new_board()
    b.place(board, 4, "X")
    assert rules.is_legal(board, 4) is False


@pytest.mark.parametrize("line", WIN_LINES)
def test_all_eight_win_lines_detected(line):
    # FUN-16: each of the eight winning lines is recognised.
    board = b.new_board()
    for idx in line:
        b.place(board, idx, "X")
    assert rules.winner(board) == "X"


def test_no_winner_on_incomplete_board():
    # FUN-16
    board = _board_from("XOX"
                        "OOX"
                        "X.O")
    assert rules.winner(board) is None


def test_winner_reports_correct_side():
    # FUN-16
    board = _board_from("OOO"
                        "X.X"
                        "..X")
    assert rules.winner(board) == "O"


def test_draw_full_board_no_winner():
    # FUN-17
    board = _board_from("XOX"
                        "XOO"
                        "OXX")
    assert rules.winner(board) is None
    assert rules.is_draw(board) is True


def test_not_draw_when_empty_cell_remains():
    # FUN-17
    board = _board_from("XOX"
                        "XO."
                        "OXX")
    assert rules.is_draw(board) is False


def test_not_draw_when_there_is_a_winner():
    # FUN-17
    board = _board_from("XXX"
                        "OO."
                        "...")
    assert rules.is_draw(board) is False
