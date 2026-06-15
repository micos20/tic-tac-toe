"""CLI prompt/announce tests (FUN-6, FUN-9, FUN-10)."""

from tictactoe import cli


def _feed(answers):
    """Return an input_fn that yields successive canned answers."""
    it = iter(answers)
    return lambda _prompt="": next(it)


def test_prompt_difficulty_accepts_valid_and_reprompts_on_invalid():
    # FUN-6
    out = []
    assert cli.prompt_difficulty(input_fn=_feed(["easy"]), output_fn=out.append) == cli.EASY
    assert cli.prompt_difficulty(input_fn=_feed(["HARD"]), output_fn=out.append) == cli.HARD
    assert cli.prompt_difficulty(input_fn=_feed(["e"]), output_fn=out.append) == cli.EASY
    # Invalid first, then valid: a re-prompt message is emitted.
    assert cli.prompt_difficulty(input_fn=_feed(["x", "hard"]), output_fn=out.append) == cli.HARD
    assert out  # at least one re-prompt message was shown


def test_prompt_replay_yes_no_and_reprompt():
    # FUN-10
    out = []
    assert cli.prompt_replay(input_fn=_feed(["y"]), output_fn=out.append) is True
    assert cli.prompt_replay(input_fn=_feed(["no"]), output_fn=out.append) is False
    assert cli.prompt_replay(input_fn=_feed(["maybe", "n"]), output_fn=out.append) is False
    assert out  # re-prompt message shown for invalid input


def test_announce_shows_exactly_one_matching_message():
    # FUN-9
    for outcome, expected in [
        (cli.HUMAN_WIN, "You win!"),
        (cli.COMPUTER_WIN, "Computer wins!"),
        (cli.DRAW, "It's a draw!"),
    ]:
        messages = []
        cli.announce(outcome, output_fn=messages.append)
        assert messages == [expected]
