# Tic-Tac-Toe

A pure-Python, standard-library-only command-line Tic-Tac-Toe game: a single human
player against a built-in computer opponent on the classic 3×3 grid. Runs on Linux,
Windows and macOS with no third-party dependencies.

## Play

```sh
python -m tictactoe
```

or, after installing (`pip install -e .`), simply:

```sh
tictactoe
```

You'll be asked to choose a difficulty:

- **easy** — the computer plays random moves.
- **hard** — the computer plays optimally (minimax) and never loses.

A starting side is chosen at random; the starting side plays **X**. During your turn,
move the cursor with the **arrow keys** and confirm a cell with the **spacebar**.
**Ctrl+C** exits at any time. After each game you're asked whether to play again.

## Architecture

The implementation mirrors the five logical modules in `architecture/` and annotates
code with StrictDoc `@relation` markers for requirement→source traceability:

| Module (`src/tictactoe/`) | Responsibility | Requirements |
|---|---|---|
| `board.py` | 3×3 grid state | FUN-11…14 |
| `rules.py` | legality, win, draw | FUN-15…17 |
| `ai_opponent.py` | random / minimax move | FUN-18…20, NFU-4 |
| `keyboard.py` | cross-platform raw keypress | NFU-1, INT-2 |
| `cli.py` | all terminal I/O, rendering | FUN-6…10, FUN-7.1/8.1/8.2, INT-3 |
| `game_controller.py` | session/turn/replay orchestration | FUN-1…5, INT-1 |

## Development

```sh
pip install -e ".[dev]"   # installs pytest (dev-only; the game itself is stdlib-only)
pytest -q
```
