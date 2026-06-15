"""Board unit tests (FUN-11..FUN-14). Pure: no terminal I/O (NFU-5)."""

from tictactoe import board as b
from tictactoe.board import EMPTY


def test_new_board_has_nine_empty_cells():
    # FUN-11
    board = b.new_board()
    assert len(board) == 9
    assert all(cell == EMPTY for cell in board)


def test_reset_clears_all_cells():
    # FUN-11
    board = b.new_board()
    b.place(board, 0, "X")
    b.place(board, 4, "O")
    b.reset(board)
    assert board == [EMPTY] * 9


def test_place_sets_only_target_cell():
    # FUN-12
    board = b.new_board()
    b.place(board, 3, "X")
    assert board[3] == "X"
    assert all(board[i] == EMPTY for i in range(9) if i != 3)


def test_with_mark_returns_copy_without_mutating():
    # FUN-12 (copy variant used by minimax)
    board = b.new_board()
    copy = b.with_mark(board, 2, "O")
    assert copy[2] == "O"
    assert board[2] == EMPTY
    assert copy is not board


def test_cells_is_snapshot_and_read_does_not_mutate():
    # FUN-13
    board = b.new_board()
    b.place(board, 1, "X")
    snapshot = b.cells(board)
    assert snapshot == board
    snapshot[1] = "O"  # mutating the snapshot must not affect the board
    assert board[1] == "X"


def test_empty_cells_exact():
    # FUN-14
    board = b.new_board()
    b.place(board, 0, "X")
    b.place(board, 8, "O")
    assert b.empty_cells(board) == [1, 2, 3, 4, 5, 6, 7]
