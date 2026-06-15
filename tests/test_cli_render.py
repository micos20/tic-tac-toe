"""CLI render and input-loop unit tests (FUN-7, FUN-7.1, FUN-8, FUN-8.1, FUN-8.2, INT-3)."""

import pytest

from tictactoe import board as b
from tictactoe import cli
from tictactoe import keyboard


def _strip_ansi(text):
    import re
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


def test_render_shows_all_nine_cells_with_marks_and_placeholder():
    # FUN-7, INT-3
    board = [
        "X", "O", b.EMPTY,
        b.EMPTY, "X", b.EMPTY,
        b.EMPTY, b.EMPTY, "O",
    ]
    out = _strip_ansi(cli.render(board))
    # Three rows separated by the fixed rule.
    rows = out.split("\n---+---+---\n")
    assert len(rows) == 3
    assert out.count("X") == 2
    assert out.count("O") == 2
    assert out.count(cli._PLACEHOLDER) == 5  # five empty cells


@pytest.mark.parametrize("cursor", range(9))
def test_exactly_cursor_cell_is_distinct(cursor):
    # FUN-7.1 / F-23: exactly the cursor cell carries the bracket marker.
    out = cli.render(b.new_board(), cursor=cursor)
    plain = _strip_ansi(out)
    assert plain.count("[") == 1
    assert plain.count("]") == 1


def test_render_without_cursor_has_no_highlight():
    # FUN-7: between turns there is no cursor highlight.
    plain = _strip_ansi(cli.render(b.new_board()))
    assert "[" not in plain and "]" not in plain


@pytest.mark.parametrize(
    "start,key,expected",
    [
        (4, keyboard.UP, 1),
        (4, keyboard.DOWN, 7),
        (4, keyboard.LEFT, 3),
        (4, keyboard.RIGHT, 5),
        (0, keyboard.UP, 0),      # clamp top
        (0, keyboard.LEFT, 0),    # clamp left
        (8, keyboard.DOWN, 8),    # clamp bottom
        (8, keyboard.RIGHT, 8),   # clamp right
    ],
)
def test_move_cursor_with_edge_clamping(start, key, expected):
    # FUN-8.1
    assert cli.move_cursor(start, key) == expected


def test_read_move_returns_confirmed_empty_cell():
    # FUN-8 / FUN-8.2: navigate then confirm an empty cell with space.
    board = b.new_board()
    keys = iter([keyboard.RIGHT, keyboard.SPACE])  # cursor 0 -> 1, confirm
    move = cli.read_move(board, read_key_fn=lambda: next(keys), output_fn=lambda _t: None)
    assert move == 1


def test_read_move_ignores_space_on_occupied_cell():
    # FUN-8.2: space on an occupied cell does not confirm; loop continues.
    board = b.new_board()
    b.place(board, 0, "X")  # cursor starts on first empty cell (index 1)
    # Try to confirm an occupied cell by moving back onto it, then move away and confirm empty.
    keys = iter([keyboard.LEFT, keyboard.SPACE, keyboard.RIGHT, keyboard.SPACE])
    move = cli.read_move(board, read_key_fn=lambda: next(keys), output_fn=lambda _t: None)
    assert move == 1  # the occupied cell 0 was rejected; returns empty cell 1
