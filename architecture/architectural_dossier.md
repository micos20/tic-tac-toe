# Architectural Dossier — Tic-Tac-Toe

---

## System Description

**What it is** — A pure command-line Tic-Tac-Toe game written in Python, runnable from a terminal on Linux, Windows, and macOS. It pits a single human player against a built-in computer opponent on the classic 3×3 grid.

**What need it covers** — Provides a quick, self-contained game of noughts and crosses with no setup or dependencies beyond Python: the system renders the board as text, validates moves, detects wins and draws, and drives the turn-by-turn game loop so the player can simply launch and play.

**Who it's built for** — Casual players at a terminal who want a fast single-player game, and developers using it as a clean reference example of game-loop design, board-state management, and a computer-opponent move strategy.

**How it's used** — The player launches the program from the terminal and chooses a difficulty (easy = random moves, hard = optimal minimax play). A starting player (human or computer) is chosen at random and plays X (the other side plays O), then turns alternate: the human moves a cursor across the 3×3 grid with the arrow keys and selects a cell with the spacebar, while the computer selects its own move per the chosen difficulty. After each move the system updates and re-renders the board and checks for a win or a draw. A single game ("best of one") decides the outcome; the system then announces the result and asks whether to play again, looping until the player declines.

**References** — Game rules and strategy: [Tic-tac-toe (Wikipedia)](https://en.wikipedia.org/wiki/Tic-tac-toe). Standard rules: a player wins by marking all three cells of any row, column, or diagonal; a full board with no winner is a draw ("cat's game"). The game is solved — perfect play by both sides forces a draw — so a computer opponent can play optimally (e.g. via minimax or a strategy-priority heuristic).

---

## Actor/Action & Workflow

### Actors

| Actor | Prefix | Description |
|-------|--------|-------------|
| Player | P | The human user at the terminal. Chooses difficulty, enters moves, and decides whether to replay. |
| System | S | The Tic-Tac-Toe program itself (including the computer opponent). Manages the board and game loop, validates input, generates the computer's moves (random or minimax), detects win/draw, and renders output. |

### Actions by Actor

**Player (P):**

| # | Action |
|---|--------|
| P-1 | Launch the game from the terminal |
| P-2 | Choose the difficulty (easy / hard) |
| P-3 | Navigate the cursor with the arrow keys and select a cell with the spacebar |
| P-4 | Choose whether to play again or quit |

**System (S):**

| # | Action |
|---|--------|
| S-1 | Prompt for and read the difficulty selection |
| S-2 | Initialise / reset the empty board |
| S-3 | Randomly choose the starting player |
| S-4 | Render the board as text |
| S-5 | Read the human's move via cursor navigation (arrow keys) and selection (spacebar) |
| S-6 | Validate a move (within range, cell empty) |
| S-7 | Generate the computer's move (random or minimax per difficulty) |
| S-8 | Apply a move and update the board state |
| S-9 | Switch the active turn |
| S-10 | Detect a win or a draw after each move |
| S-11 | Announce the game result |
| S-12 | Ask to replay and read the answer |
| S-13 | Exit the program |

### Workflows

#### Workflow 1 — Game session (launch to exit)

1. **Launch** — Player starts the program (P-1).
2. **Select difficulty** — System prompts; Player chooses easy or hard (S-1, P-2).
3. **Set up game** — System initialises the empty board (S-2) and randomly picks the starting player (S-3); the starting side plays X and the other plays O.
4. **Render** — System renders the board as text (S-4).
5. **Turn loop** — repeat until the game ends:
   - If it is the human's turn: System renders the board with a highlighted cursor cell and reads keypresses — arrow keys move the cursor, the spacebar confirms the highlighted cell (S-5); the selection is validated (S-6) and an occupied cell cannot be confirmed.
   - If it is the computer's turn: System generates a move per the chosen difficulty (S-7).
   - System applies the move and updates the board (S-8), re-renders it (S-4), then checks for a win or draw (S-10).
   - If the game is not over, System switches the active turn (S-9) and loops.
6. **Announce result** — System announces win, loss, or draw (S-11).
7. **Replay decision** — System asks whether to play again (S-12); Player answers (P-4). If yes, go to step 2 (difficulty is re-selected for each new game); if no, continue.
8. **Exit** — System exits the program (S-13).

---

## Logical Design

The system decomposes into five logical modules inside a single boundary, with the
human **Player** as the only external actor. The **Game Controller** is the orchestrator:
it is activated when the Player starts the game and then drives every other module. The
**CLI** is a pure presentation/input boundary (the Controller hands it the board to
render). **Rules** and **Board** are pure leaves with no outgoing dependencies — Rules
receives a board to judge win/draw/legality, and Board simply holds the grid state. The
**AI Opponent** reuses **Board** to enumerate empty cells and simulate candidate moves, and
**Rules** to score positions during minimax (hard difficulty); Board therefore has two inbound
edges (Game Controller and AI Opponent) but remains a pure leaf with no outgoing dependencies.

![Logical Design](diagrams/logical_design.svg)

<!-- Source: architecture/diagrams/logical_design.puml
     Diagram type: component diagram (@startuml / @enduml)
     Edit the .puml file, then run export_puml.py to refresh the SVG.
     Every module box carries a <<N>> coupling badge (inbound + outbound dependencies). -->

### Coupling Summary

Coupling index = inbound + outbound module dependencies (the external Player actor is not
a module, so its edges do not count). No cyclic dependencies; max index is 4, well under
the rework threshold of 12.

| Module | Inbound | Outbound | Coupling index | Status |
|--------|---------|----------|----------------|--------|
| Game Controller | 0 | 4 | 4 | OK |
| AI Opponent | 1 | 2 | 3 | OK |
| Rules | 2 | 0 | 2 | OK |
| Board | 2 | 0 | 2 | OK |
| CLI | 1 | 0 | 1 | OK |

<!-- Status: "OK", or "⚠ review (>12)" when the coupling index exceeds 12. -->
<!-- Cyclic dependencies: none. -->

---

## Functional Breakdown

<!-- WBS diagram: root → module (must match Logical Design) → leaf components (F-N).
     Leaf nodes use ***_ (no box). Rendered from the .puml source file. -->

![Functional Breakdown](diagrams/functional_breakdown.svg)

<!-- Source: architecture/diagrams/functional_breakdown.puml
     Diagram type: WBS diagram (@startwbs / @endwbs)
     Edit the .puml file, then run export_puml.py to refresh the SVG.
     Module names at ** level must match Logical Design module labels exactly. -->

### Function Index

<!-- Registry of all F-N component IDs. IDs are permanent — never change on rename.
     On rename: update Label and/or Module column only.
     On deletion: set Notes to "(deleted)".
     On move: update Module column only. -->

| ID | Label | Module | Notes |
|----|-------|--------|-------|
| F-1 | Run game session (entry point) | Game Controller | |
| F-2 | Set up new game | Game Controller | |
| F-3 | Choose starting player at random | Game Controller | |
| F-4 | Run turn loop | Game Controller | |
| F-5 | Manage replay loop | Game Controller | |
| F-6 | Prompt for difficulty | CLI | |
| F-7 | Render board (highlight cursor cell) | CLI | |
| F-8 | Read player move (interactive cursor input) | CLI | |
| F-9 | Announce result | CLI | |
| F-10 | Prompt for replay | CLI | |
| F-11 | Create / reset board | Board | |
| F-12 | Place mark on cell | Board | |
| F-13 | Read board state | Board | |
| F-14 | List empty cells | Board | |
| F-15 | Validate move legality | Rules | |
| F-16 | Detect winner | Rules | |
| F-17 | Detect draw | Rules | |
| F-18 | Select computer move (by difficulty) | AI Opponent | |
| F-19 | Pick random move (easy) | AI Opponent | |
| F-20 | Compute minimax move (hard) | AI Opponent | |
| F-21 | Move cursor with arrow keys | CLI | |
| F-22 | Confirm cell with spacebar | CLI | |
| F-23 | Highlight cursor cell | CLI | |

---

## Requirements

<!-- Requirements are maintained in architecture/requirements/*.sdoc (StrictDoc format).
     The Markdown preview below is regenerated from those .sdoc files; the regeneration
     command is shown at the top of requirements.md itself. Stage both files together. -->

Browse requirements: [dossier-references/requirements.md](dossier-references/requirements.md)

**Live server (with edit UI)** — requires `strictdoc_config.py` at the project root:
```
# Windows:        .venv\Scripts\activate
# macOS/Linux:    source .venv/bin/activate
strictdoc server .
```
Then open http://localhost:5111

> Source files: `architecture/requirements/*.sdoc`
> After editing requirements, regenerate the Markdown preview (see the command at the top
> of `dossier-references/requirements.md`), then stage `architecture/dossier-references/requirements.md`.

---

## Architectural Style

**Chosen style:** Monolithic — a single deployable Python package, with the five logical
modules (Game Controller, CLI, Board, Rules, AI Opponent) as internal boundaries. Internally
it follows a layered / MVC-ish separation: presentation (CLI) → orchestration (Game
Controller) → pure domain core (Board, Rules, AI Opponent).

**Why it fits:**
- The whole game runs as a single process for a single local user; there is no network,
  distribution, or independent-scaling driver in any requirement.
- NFU-1 (run with a standard Python 3 install) and NFU-2 (standard-library only) point
  squarely at one self-contained artifact with no external services or packages.
- The Logical Design is a small hub-and-spoke: the Game Controller orchestrates, the CLI is
  the presentation/I-O boundary, and Board / Rules / AI Opponent form a pure domain core.
  This maps directly onto internal modules of one program.
- NFU-5 (modularity & testability) is satisfied *within* the monolith — the pure modules are
  import-and-test with no terminal I/O, matching the Logical Design dependencies.

**Alternatives considered:**
- **Layered** — credible, since the modules do separate by concern (presentation vs domain).
  Not chosen as the top-level style because the dependencies are not a strict downward-only
  stack: the Game Controller is a hub that calls both the presentation (CLI) and the domain
  (Board/Rules/AI), which is more orchestrator-and-spokes than clean layers. "Layered" is
  retained as a description of the monolith's internal structure rather than the overall style.
- **Pipeline / data-flow** — rejected. Although the game workflow was described stage by
  stage, the runtime is an interactive loop over shared board state, not a linear
  source → transform → sink chain, so a pipeline framing would misrepresent the design.

---

## Physical Design

*Diagrams will be added as exports from `architecture/diagrams/` once the module structure stabilises. The Physical Design realises the architectural style chosen above.*

**Anticipated layout (provisional, no code yet).** Realising the Monolithic style, the system
is expected to be a single Python package with roughly one module per logical building block —
e.g. `game_controller`, `cli`, `board`, `rules`, `ai_opponent` — plus a thin console entry
point (F-1) and a cross-platform raw-keypress helper supporting the interactive input
(NFU-1, INT-2). A module-layout diagram will be added here once the source tree exists; run
`/architecture:design validate` after implementation to check the code against this dossier.

<!-- Add image links here as implementation progresses:
     ![Module Layout](diagrams/physical_design.svg) -->
