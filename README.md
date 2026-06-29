# Tic-Tac-Toe

> **Not a production app.** This repository is a worked example and test case for the
> [Claude Code](https://claude.ai/code) **`architecture:design`** skill — a workflow that drives
> software development from a living architectural dossier backed by formal requirements
> (StrictDoc `.sdoc`) and PlantUML diagrams. The game itself is intentionally simple so the
> focus stays on the design-to-code pipeline, not the application domain.

A pure-Python, standard-library-only command-line Tic-Tac-Toe game: a single human player
against a built-in computer opponent on the classic 3×3 grid. Runs on Linux, Windows, and
macOS with no third-party dependencies.

---

## Table of Contents

- [Playing the game](#playing-the-game)
- [Architecture-design skill](#architecture-design-skill)
- [Repository layout](#repository-layout)
- [Module overview](#module-overview)
- [StrictDoc — requirements traceability](#strictdoc--requirements-traceability)
- [Development](#development)

---

## Playing the game

### Quick start (no install)

```sh
python -m tictactoe
```

### Installed entry-point

```sh
pip install -e .
tictactoe
```

### Gameplay

1. **Choose difficulty** — type `easy` or `hard` and press Enter.
   - `easy` — the computer picks a random legal cell.
   - `hard` — the computer plays optimally via minimax and never loses.

2. **Starting player** — chosen at random. The starting side always plays **X**; the other
   side plays **O**.

3. **Your turn** — use the **arrow keys** to move the cursor across the 3×3 board, then press
   **Space** to claim the highlighted cell.

4. **End of game** — the result (win / loss / draw) is announced, then you're asked whether
   to play again. Press `y` to replay or `n` to exit. **Ctrl+C** quits at any time.

### Controls

| Key | Action |
|-----|--------|
| Arrow keys | Move cursor |
| Space | Select cell |
| Ctrl+C | Quit |

---

## Architecture-design skill

This repository was built end-to-end using the `/architecture:design` skill inside Claude Code.
The workflow follows a **three-artifact loop**: dossier → requirements → diagrams → code → back to
requirements.

### Skill commands used

| Command | Purpose |
|---------|---------|
| `/architecture:design from scratch` | Interactive session to draft all three artifacts from a blank slate |
| `/architecture:design from design` | Fill in missing artifacts from a partially-written dossier |
| `/architecture:design validate` | Cross-check the code against the requirements and report drift |
| `/architecture:design bootstrap` | (Re-)create the scaffold, StrictDoc config, and git repo |

### Design-to-code rule

Every time a new behaviour is added or changed the workflow is:

1. Add or update the requirement in the relevant `.sdoc` file.
2. Implement the change and annotate the code with a `@relation` marker referencing the
   requirement UID (e.g. `# @relation(FUN-7, scope=function)`).
3. Regenerate the requirements preview (`architecture/dossier-references/requirements.md`).
4. Run `/architecture:design validate` to confirm no drift was introduced.

---

## Repository layout

```
tic-tac-toe/
├── src/tictactoe/          # Game implementation
│   ├── board.py
│   ├── rules.py
│   ├── ai_opponent.py
│   ├── keyboard.py
│   ├── cli.py
│   └── game_controller.py
├── tests/                  # pytest test suite
├── architecture/
│   ├── architectural_dossier.md          # Living design document
│   ├── requirements/
│   │   ├── functional_requirements.sdoc  # FUN-* requirements
│   │   ├── nonfunctional_requirements.sdoc  # NFU-* requirements
│   │   ├── interface_requirements.sdoc   # INT-* requirements
│   │   └── grammar.sgra                 # Shared StrictDoc grammar
│   ├── diagrams/
│   │   ├── logical_design.puml / .svg
│   │   └── functional_breakdown.puml / .svg
│   └── dossier-references/
│       └── requirements.md              # Generated requirements preview
├── strictdoc_config.py     # StrictDoc server configuration
├── pyproject.toml
└── CLAUDE.md               # Claude Code project instructions
```

---

## Module overview

All source lives under `src/tictactoe/`. Each module maps to one logical component in the
architectural dossier and carries `@relation` markers that link it to the relevant requirements.

| Module | Responsibility | Requirements |
|--------|---------------|-------------|
| `board.py` | 3×3 grid state: initialise, get, set, iterate cells | FUN-11…14 |
| `rules.py` | Move legality, win detection, draw detection | FUN-15…17 |
| `ai_opponent.py` | Random move (easy) and minimax move (hard) | FUN-18…20, NFU-4 |
| `keyboard.py` | Cross-platform raw keypress capture (no curses) | NFU-1, INT-2 |
| `cli.py` | Terminal rendering, difficulty prompt, move input, result display | FUN-6…10, INT-3 |
| `game_controller.py` | Session / turn / replay orchestration, entry point | FUN-1…5, INT-1 |

---

## StrictDoc — requirements traceability

The `architecture/requirements/` directory contains formal requirements in
[StrictDoc](https://strictdoc.readthedocs.io/) `.sdoc` format. StrictDoc can serve a
browser-based traceability view that links every requirement to the source lines that
implement it.

### Start the StrictDoc server

```sh
pip install strictdoc
strictdoc server .
```

Then open http://localhost:5111 in your browser. The **Traceability** and **Deep Traceability**
screens show the full requirement → source map.

### Requirement prefixes

| Prefix | Meaning |
|--------|---------|
| `FUN-N` | Functional requirement |
| `NFU-N` | Non-functional requirement |
| `INT-N` | Interface requirement |

### Reading `@relation` markers in the code

```python
# @relation(FUN-18, scope=function)
def random_move(board):
    ...
```

`scope` values: `line`, `range_start` / `range_end`, `function`, `class`, `file`.

---

## Development

### Setup

```sh
# clone
git clone https://github.com/micos20/tic-tac-toe.git
cd tic-tac-toe

# create a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# install in editable mode with dev dependencies
pip install -e ".[dev]"
```

### Run tests

```sh
pytest -q
```

### Run from source without installing

```sh
python -m tictactoe
```

### Footer


### Linting / formatting

The project has no mandatory linter configured; run your preferred tool (e.g. `ruff`, `black`)
locally or add one to the `[project.optional-dependencies]` section in `pyproject.toml`.
