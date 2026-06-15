"""Game Controller tests (FUN-1..FUN-5). CLI/AI are monkeypatched — no real I/O."""

import random

from tictactoe import ai_opponent
from tictactoe import cli
from tictactoe import game_controller as gc


def test_random_start_is_approximately_balanced():
    # FUN-3: each side starts (plays X) with roughly equal frequency.
    rng = random.Random(7)
    human_first = 0
    trials = 4000
    for _ in range(trials):
        _board, human_mark, _computer_mark = gc.setup_game(rng)
        if human_mark == "X":
            human_first += 1
    assert abs(human_first - trials / 2) < trials * 0.1  # within 10%


def test_setup_game_starts_with_empty_board_and_assigns_x_to_starter():
    # FUN-2 / FUN-3
    board, human_mark, computer_mark = gc.setup_game(random.Random(0))
    assert board.count(" ") == 9
    assert {human_mark, computer_mark} == {"X", "O"}


def test_turn_loop_alternates_and_stops_at_win(monkeypatch):
    # FUN-4: human (X) wins the top row; turns alternate and loop stops at the win.
    monkeypatch.setattr(gc, "setup_game", lambda rng=None: (gc.board_module.new_board(), "X", "O"))

    human_moves = iter([0, 1, 2])
    monkeypatch.setattr(cli, "read_move", lambda board: next(human_moves))

    computer_calls = {"n": 0}

    def fake_ai(board, mark, difficulty, rng=None):
        computer_calls["n"] += 1
        return [3, 4][computer_calls["n"] - 1]

    monkeypatch.setattr(ai_opponent, "select_move", fake_ai)

    announced = []
    monkeypatch.setattr(cli, "announce", lambda outcome, **k: announced.append(outcome))
    monkeypatch.setattr(cli, "show_board", lambda board, **k: None)

    gc.play_game("easy")

    assert announced == [cli.HUMAN_WIN]
    # Human moved 3 times, computer twice — loop stopped at the win, no extra calls.
    assert computer_calls["n"] == 2


def test_turn_loop_detects_draw(monkeypatch):
    # FUN-4 / FUN-17: a full board with no winner announces a draw.
    monkeypatch.setattr(gc, "setup_game", lambda rng=None: (gc.board_module.new_board(), "X", "O"))

    # X: 0,2,3,7,8   O: 1,4,5,6  -> board X O X / X O O / O X X  (draw)
    human_moves = iter([0, 2, 3, 7, 8])
    comp_moves = iter([1, 4, 5, 6])
    monkeypatch.setattr(cli, "read_move", lambda board: next(human_moves))
    monkeypatch.setattr(ai_opponent, "select_move", lambda b, m, d, rng=None: next(comp_moves))

    announced = []
    monkeypatch.setattr(cli, "announce", lambda outcome, **k: announced.append(outcome))
    monkeypatch.setattr(cli, "show_board", lambda board, **k: None)

    gc.play_game("easy")
    assert announced == [cli.DRAW]


def test_main_replay_then_decline(monkeypatch):
    # FUN-5 / FUN-1: replaying starts a fresh game (with a new difficulty prompt);
    # declining ends the program.
    prompts = {"difficulty": 0}

    def fake_difficulty():
        prompts["difficulty"] += 1
        return "easy"

    games = {"n": 0}
    replies = iter([True, False])  # play again once, then decline

    monkeypatch.setattr(cli, "prompt_difficulty", fake_difficulty)
    monkeypatch.setattr(gc, "play_game", lambda difficulty: games.__setitem__("n", games["n"] + 1))
    monkeypatch.setattr(cli, "prompt_replay", lambda: next(replies))

    gc.main()

    assert games["n"] == 2          # two games played
    assert prompts["difficulty"] == 2  # difficulty re-prompted each game
