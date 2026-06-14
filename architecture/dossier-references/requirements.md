# Requirements

> Auto-generated — do not edit directly.
> Source: `architecture/requirements/*.sdoc`
> To update: run `python ..\claude-plugins\plugins\architecture\skills\design\scripts\generate_requirements_md.py`
> Live edit UI: activate the venv (`.venv\Scripts\activate` on Windows, `source .venv/bin/activate` on macOS/Linux), then `strictdoc server .` → http://localhost:5111

---

## Functional Requirements

| UID | Title | Status | Functions |
| --- | --- | --- | --- |
| FUN-1 | Run game session | DRAFT | F-1 |
| FUN-2 | Set up new game | DRAFT | F-2 |
| FUN-3 | Random starting player | DRAFT | F-3 |
| FUN-4 | Run turn loop | DRAFT | F-4, F-15 |
| FUN-5 | Manage replay loop | DRAFT | F-5 |
| FUN-6 | Prompt for difficulty | DRAFT | F-6 |
| FUN-7 | Render board | DRAFT | F-7 |
| FUN-7.1 | Highlight cursor cell | DRAFT | F-23, F-7 |
| FUN-8 | Read player move | DRAFT | F-8 |
| FUN-8.1 | Arrow-key cursor navigation | DRAFT | F-21 |
| FUN-8.2 | Spacebar cell confirmation | DRAFT | F-22 |
| FUN-9 | Announce result | DRAFT | F-9 |
| FUN-10 | Prompt for replay | DRAFT | F-10 |
| FUN-11 | Create / reset board | DRAFT | F-11 |
| FUN-12 | Place mark on cell | DRAFT | F-12 |
| FUN-13 | Read board state | DRAFT | F-13 |
| FUN-14 | List empty cells | DRAFT | F-14 |
| FUN-15 | Validate move legality | DRAFT | F-15 |
| FUN-16 | Detect winner | DRAFT | F-16 |
| FUN-17 | Detect draw | DRAFT | F-17 |
| FUN-18 | Select computer move | DRAFT | F-18 |
| FUN-19 | Pick random move (easy) | DRAFT | F-19, F-14 |
| FUN-20 | Compute minimax move (hard) | DRAFT | F-20, F-16, F-17, F-14, F-12 |

### FUN-1 — Run game session

**Status:** DRAFT | **Functions:** F-1

**Statement:**

The system shall provide a single command-line entry point that starts and runs a complete game session from launch until the player chooses to exit.

**Acceptance Criteria:**

Launching the program with no arguments starts a session immediately; the session runs until the player declines to replay, after which the program terminates cleanly with a normal exit.

**Means of Compliance:**

Demonstration — run the console entry point and observe a complete session from launch to clean exit; a smoke test invokes the no-argument entry point and asserts it starts and terminates without error. The run()/main() routine in the Game Controller wires the CLI, Board, Rules and AI Opponent modules and drives the session loop, exposed as the package console entry point.

---

### FUN-2 — Set up new game

**Status:** DRAFT | **Functions:** F-2

**Statement:**

Before each game the system shall initialise an empty board and reset all per-game turn state.

**Acceptance Criteria:**

At the start of every game the board contains nine empty cells and no residual state from a previous game remains.

**Means of Compliance:**

Test — a unit test asserts that after setup the board has nine empty cells and the active-player state is reset, with no residue from a prior game. Setup calls the Board create/reset function (F-11) and resets the Controller's active-player tracking.

---

### FUN-3 — Random starting player

**Status:** DRAFT | **Functions:** F-3

**Statement:**

The system shall choose which side (human or computer) takes the first turn uniformly at random at the start of each game; the side that takes the first turn plays X and the other side plays O.

**Acceptance Criteria:**

Over many games each side is selected first with approximately equal frequency; the selected side takes the first turn of that game and plays X, while the other side plays O.

**Means of Compliance:**

Test — a statistical test runs many setups and asserts each side starts first with roughly equal frequency within a tolerance, and that the chosen side takes the first turn. Game setup picks the starting side via the standard-library random module.

---

### FUN-4 — Run turn loop

**Status:** DRAFT | **Functions:** F-4, F-15

**Statement:**

The system shall alternate turns between the human and the computer, applying each move to the board and ending the game when a win or a draw is detected.

**Acceptance Criteria:**

Turns alternate strictly between the two sides; after each applied move the board is re-rendered and evaluated for win/draw; the loop ends as soon as a terminal state is reached and does not request further moves.

**Means of Compliance:**

Test — a scripted-game test drives a sequence of moves and asserts that turns alternate, each move is validated and applied, the board is evaluated, and the loop stops at the first win/draw without requesting further moves. The Controller turn loop obtains a move (CLI F-8 for the human, AI F-18 for the computer), validates it via the Rules legality check (F-15), applies it via Board place-mark (F-12), checks Rules win/draw (F-16/F-17), and switches sides between turns.

---

### FUN-5 — Manage replay loop

**Status:** DRAFT | **Functions:** F-5

**Statement:**

After a game ends the system shall ask the player whether to play again; on confirmation it shall start a new game (re-prompting for difficulty), and otherwise exit.

**Acceptance Criteria:**

Choosing to replay starts a fresh game preceded by a new difficulty prompt; declining ends the program.

**Means of Compliance:**

Demonstration — finish a game, choose replay and observe a fresh game preceded by a new difficulty prompt, then decline and observe the program exit; a test drives both the replay and decline branches. The Controller wraps each game in an outer loop driven by the CLI replay prompt (F-10) and re-invokes the difficulty prompt (F-6) on each new game.

---

### FUN-6 — Prompt for difficulty

**Status:** DRAFT | **Functions:** F-6

**Statement:**

The system shall prompt the player to choose a difficulty level - easy or hard - and read the selection, re-prompting on invalid input.

**Acceptance Criteria:**

The prompt clearly offers easy and hard; a valid choice is accepted and returned; any unrecognised input is rejected and the prompt repeats.

**Means of Compliance:**

Test — a unit test feeds valid and invalid inputs and asserts that a valid choice is returned and unrecognised input triggers a re-prompt. The CLI reads a line from standard input, validates it against the allowed difficulty options, and returns the selected difficulty.

---

### FUN-7 — Render board

**Status:** DRAFT | **Functions:** F-7

**Statement:**

The system shall display the current 3x3 board as a text grid after every change, highlighting the cell currently under the cursor during the human player's turn.

**Acceptance Criteria:**

The rendered grid shows all nine cells with their marks or empty placeholders and reflects the latest board state; during a human move the cursor cell is visually distinguished from the others.

**Means of Compliance:**

Test — a unit test renders known board states and asserts the grid shows all nine cells with their marks or placeholders and that a supplied cursor cell is distinctly marked; Demonstration confirms the live display updates after each change. The CLI formats the board supplied by the Controller into an ASCII grid and applies a visual highlight to the cursor cell when a cursor position is provided.

---

#### FUN-7.1 — Highlight cursor cell

**Status:** DRAFT | **Functions:** F-23, F-7

**Statement:**

When rendering the board during a human move, the system shall visibly distinguish the cell currently under the cursor from all other cells so the player can always see the cursor position.

**Acceptance Criteria:**

At every cursor position the corresponding cell is rendered with a distinct visual marker and no other cell carries that marker; moving the cursor moves the highlight to the newly selected cell.

**Means of Compliance:**

Test — a render unit test asserts exactly the cursor cell carries the distinct marker for each cursor position and that the highlight follows the cursor; Demonstration confirms legibility across terminals. The CLI render function marks the cursor cell distinctly - bracketing it (e.g. [X] versus a plain cell) and optionally applying ANSI inverse video where supported - legibly on Linux, Windows and macOS terminals.

---

### FUN-8 — Read player move

**Status:** DRAFT | **Functions:** F-8

**Statement:**

The system shall capture the human player's move through an interactive keyboard loop that renders the board with a cursor, reads keypresses, and returns the cell the player confirms.

**Acceptance Criteria:**

During the human's turn the player can move a cursor and confirm a cell without typing coordinates; the loop returns only a legal, confirmed cell and continues until such a confirmation occurs.

**Means of Compliance:**

Demonstration — during a human turn, move the cursor and confirm a cell without typing coordinates and observe that only a legal confirmed cell is returned and that the loop continues until then. The CLI runs an input loop that reads single keypresses in raw mode (msvcrt.getch on Windows; termios/tty on Linux and macOS), dispatching arrow keys to cursor movement (F-21) and the spacebar to confirmation (F-22), and returns the confirmed cell to the Controller.

---

#### FUN-8.1 — Arrow-key cursor navigation

**Status:** DRAFT | **Functions:** F-21

**Statement:**

While the system is reading a human move, the arrow keys shall move the cursor one cell up, down, left, or right across the grid, clamped at the board edges.

**Acceptance Criteria:**

Each arrow key moves the cursor exactly one cell in its direction; movement that would leave the 3x3 grid is ignored and the cursor stays in place; the highlighted cell updates accordingly.

**Means of Compliance:**

Test — a unit test on the cursor-update helper asserts each arrow moves the cursor one cell and that edge moves are clamped (the cursor is unchanged); Demonstration confirms the highlight tracks the cursor live. The CLI input loop (F-8) decodes arrow-key escape sequences / scan codes and updates the cursor row and column with edge clamping before re-rendering.

---

#### FUN-8.2 — Spacebar cell confirmation

**Status:** DRAFT | **Functions:** F-22

**Statement:**

While the system is reading a human move, the spacebar shall confirm the highlighted cell as the player's move; confirmation shall be rejected if the highlighted cell is already occupied.

**Acceptance Criteria:**

Pressing space on an empty highlighted cell returns that cell as the move and ends the input loop; pressing space on an occupied cell does not confirm and leaves the cursor active for further navigation.

**Means of Compliance:**

Test — a unit test asserts that space on an empty highlighted cell returns it and ends the loop, while space on an occupied cell does not confirm; Demonstration confirms the behaviour interactively. The CLI input loop (F-8) checks whether the highlighted cell is empty in the board it is already rendering; an empty cell ends the loop and is returned, while an occupied one is ignored. (Move legality is independently enforced by the Controller via the Rules check, FUN-4.)

---

### FUN-9 — Announce result

**Status:** DRAFT | **Functions:** F-9

**Statement:**

The system shall announce the outcome of each game - human win, computer win, or draw - to the player.

**Acceptance Criteria:**

At game end exactly one outcome message is displayed and it matches the actual result of the game.

**Means of Compliance:**

Test — a unit test asserts that exactly one outcome message is shown and that it matches the game result for the win, lose and draw cases. The CLI prints a result message selected from the outcome the Controller derives via the Rules win/draw checks.

---

### FUN-10 — Prompt for replay

**Status:** DRAFT | **Functions:** F-10

**Statement:**

The system shall ask the player whether to play another game and read a yes/no answer, re-prompting on invalid input.

**Acceptance Criteria:**

The replay prompt accepts an affirmative or negative answer and returns the corresponding decision; unrecognised input causes a re-prompt.

**Means of Compliance:**

Test — a unit test feeds affirmative, negative and invalid answers and asserts the correct boolean is returned and that invalid input re-prompts. The CLI reads standard input, interprets common yes/no responses, and returns a boolean decision to the Controller.

---

### FUN-11 — Create / reset board

**Status:** DRAFT | **Functions:** F-11

**Statement:**

The system shall represent the 3x3 playing board and provide an operation to create or reset it to an all-empty state.

**Acceptance Criteria:**

A newly created or reset board has exactly nine empty cells and no marks.

**Means of Compliance:**

Test — a Board unit test asserts that a newly created or reset board has exactly nine empty cells and no marks. The Board module holds a nine-cell data structure and provides an initialisation/reset function that clears all cells.

---

### FUN-12 — Place mark on cell

**Status:** DRAFT | **Functions:** F-12

**Statement:**

The system shall place a given side's mark into a specified empty cell of the board, leaving all other cells unchanged.

**Acceptance Criteria:**

After placing a mark, the target cell holds that mark and every other cell retains its previous value.

**Means of Compliance:**

Test — a Board unit test places a mark and asserts the target cell holds it while every other cell is unchanged. The Board module provides a set-cell operation that writes the mark at the given index.

---

### FUN-13 — Read board state

**Status:** DRAFT | **Functions:** F-13

**Statement:**

The system shall expose the current contents of the board so that other modules can render it and evaluate rules without mutating it.

**Acceptance Criteria:**

Callers can read the value (empty, X, or O) of every cell; reading does not alter board state.

**Means of Compliance:**

Test — a Board unit test reads every cell and asserts the returned values match the board and that reading does not mutate it. The Board module provides a read accessor returning a snapshot or read-only view of the grid.

---

### FUN-14 — List empty cells

**Status:** DRAFT | **Functions:** F-14

**Statement:**

The system shall provide the set of currently empty cells of the board.

**Acceptance Criteria:**

The returned collection contains exactly the cells with no mark and excludes all occupied cells.

**Means of Compliance:**

Test — a Board unit test on mixed boards asserts the returned collection is exactly the empty cells and excludes occupied ones. The Board module scans the grid and returns the indices of all empty cells.

---

### FUN-15 — Validate move legality

**Status:** DRAFT | **Functions:** F-15

**Statement:**

The system shall determine whether a proposed move refers to an in-range cell that is currently empty.

**Acceptance Criteria:**

A move targeting an out-of-range index or an occupied cell is reported illegal; a move to an in-range empty cell is reported legal.

**Means of Compliance:**

Test — a Rules unit test asserts out-of-range and occupied cells are reported illegal and in-range empty cells legal. The Rules module checks the proposed cell index against the board bounds and the emptiness of the board passed to it.

---

### FUN-16 — Detect winner

**Status:** DRAFT | **Functions:** F-16

**Statement:**

The system shall detect when a side has marked all three cells of any row, column, or diagonal and identify the winning side.

**Acceptance Criteria:**

All eight winning lines are recognised and the winning side reported; a board with no completed line reports no winner.

**Means of Compliance:**

Test — a Rules unit test exercises all eight winning lines and asserts the winning side is reported, and that a board with no completed line reports no winner. The Rules module evaluates the eight win lines against the board passed to it and returns the winning side if any.

---

### FUN-17 — Detect draw

**Status:** DRAFT | **Functions:** F-17

**Statement:**

The system shall detect a draw when the board is completely filled and no side has won.

**Acceptance Criteria:**

A full board with no winning line is reported as a draw; a board with any empty cell or a winner is not.

**Means of Compliance:**

Test — a Rules unit test asserts that a full board with no winning line is reported a draw, while a board with any empty cell or a winner is not. The Rules module reports a draw when the winner check finds no winner and the board has no empty cells.

---

### FUN-18 — Select computer move

**Status:** DRAFT | **Functions:** F-18

**Statement:**

The system shall select the computer's move according to the chosen difficulty and guarantee the selected move is legal.

**Acceptance Criteria:**

In easy mode a randomly chosen legal move is produced; in hard mode an optimal move is produced; in both modes the returned move targets an empty cell.

**Means of Compliance:**

Test — a unit test asserts that easy mode returns a random legal move and hard mode an optimal one, both targeting an empty cell, across representative positions. The AI Opponent dispatch function routes to the random strategy (F-19) or the minimax strategy (F-20) based on the difficulty and returns the chosen cell.

---

### FUN-19 — Pick random move (easy)

**Status:** DRAFT | **Functions:** F-19, F-14

**Statement:**

In easy mode the system shall choose the computer's move uniformly at random among the currently empty cells.

**Acceptance Criteria:**

The chosen cell is always empty; across many calls on the same position the selection is approximately uniform over the empty cells.

**Means of Compliance:**

Test — a unit test asserts the chosen cell is always empty and that, over many calls on one position, selection is approximately uniform over the empty cells. The AI Opponent obtains the empty cells (F-14) and selects one with the standard-library random module.

---

### FUN-20 — Compute minimax move (hard)

**Status:** DRAFT | **Functions:** F-20, F-16, F-17, F-14, F-12

**Statement:**

In hard mode the system shall choose an optimal move using the minimax algorithm such that the computer never loses.

**Acceptance Criteria:**

On hard difficulty the computer never loses a game; it draws against perfect play and wins whenever the opponent makes a losing error.

**Means of Compliance:**

Test — a self-play and fixed-position test asserts the hard AI never loses: it draws against perfect play and wins when the opponent makes a losing error. The AI Opponent runs a minimax search over the game tree, enumerating empty cells via Board (F-14) and simulating candidate moves on board copies via Board place-mark (F-12), scoring terminal positions via the Rules win/draw checks (F-16/F-17), and returns a move with the optimal score.

---

---

## Interface Requirements

| UID | Title | Status | Functions |
| --- | --- | --- | --- |
| INT-1 | Command-line invocation | DRAFT | F-1 |
| INT-2 | Keyboard control bindings | DRAFT | F-8, F-21, F-22 |
| INT-3 | Terminal board rendering format | DRAFT | F-7, F-23 |

### INT-1 — Command-line invocation

**Status:** DRAFT | **Functions:** F-1

**Statement:**

The system shall be invoked as a single console command with no required arguments; difficulty and replay choices are made interactively at runtime rather than through command-line flags.

**Acceptance Criteria:**

Conformance to the no-argument console contract: running the command with no arguments starts the game and reaches the difficulty prompt, and the program neither requires nor depends on positional arguments or flags to play.

**Means of Compliance:**

Demonstration — invoke the console command with no arguments and observe the game start and reach the difficulty prompt; Test asserts the no-argument entry point starts without error. A console entry point that accepts no required CLI arguments drives the game purely through interactive prompts (difficulty, moves, replay).

---

### INT-2 — Keyboard control bindings

**Status:** DRAFT | **Functions:** F-8, F-21, F-22

**Statement:**

During a human move the system shall map the four arrow keys to cursor movement (up, down, left, right) and the spacebar to confirming the highlighted cell, with consistent behaviour across platforms; Ctrl+C terminates the program as the standard interrupt.

**Acceptance Criteria:**

Conformance to the key-binding contract: on Linux, Windows and macOS the arrow keys move the cursor and the spacebar confirms a cell, and Ctrl+C exits the program at any prompt.

**Means of Compliance:**

Demonstration — on each platform exercise the four arrow keys, the spacebar and Ctrl+C and confirm the bound behaviour; Inspection of the key-decoding table confirms the mappings. The CLI input loop decodes the platform-specific key codes for the arrow keys and space (F-21, F-22) and lets the standard KeyboardInterrupt propagate for Ctrl+C.

---

### INT-3 — Terminal board rendering format

**Status:** DRAFT | **Functions:** F-7, F-23

**Statement:**

The system shall render the board to the terminal as a 3x3 text grid showing X and O for played cells, a placeholder for empty cells, consistent row and column separators, and a visible highlight on the cursor cell.

**Acceptance Criteria:**

Conformance to the render format: the output shows three rows of three cells with consistent separators; played cells show X or O, empty cells show a placeholder, and the cursor cell is visually distinct from all others.

**Means of Compliance:**

Test — a render unit test asserts the formatted grid has three rows of three cells with the fixed separators, X/O for played cells, a placeholder for empty cells, and a distinct cursor cell; Demonstration confirms legibility in a real terminal. The CLI render function (F-7) builds the grid string with fixed separators and applies the cursor highlight (F-23) to the active cell.

---

---

## Non-Functional Requirements

| UID | Title | Status | Functions |
| --- | --- | --- | --- |
| NFU-1 | Cross-platform portability | DRAFT | F-8, F-21, F-22 |
| NFU-2 | Standard-library only | DRAFT |  |
| NFU-3 | Responsive input | DRAFT | F-7, F-8 |
| NFU-4 | Hard-mode move latency | DRAFT | F-20 |
| NFU-5 | Modularity and testability | DRAFT | F-11, F-15, F-16, F-18 |

### NFU-1 — Cross-platform portability

**Status:** DRAFT | **Functions:** F-8, F-21, F-22

**Statement:**

The system shall run on Linux, Windows, and macOS using a standard Python 3 installation, and the interactive arrow-key and spacebar input shall work on all three platforms.

**Acceptance Criteria:**

On each of Linux, Windows and macOS with only a standard Python 3 installation (environment), the game launches and is fully playable with no platform-specific setup, and cursor navigation and cell confirmation behave identically across the three.

**Means of Compliance:**

Demonstration — run the game on Linux, Windows and macOS and confirm launch, cursor navigation and cell confirmation behave identically; Inspection of the input layer confirms the platform branches. Raw single-keypress reading is abstracted behind a platform-neutral helper that uses msvcrt on Windows and termios/tty on Linux and macOS; all other code is platform-independent standard Python.

---

### NFU-2 — Standard-library only

**Status:** DRAFT

**Statement:**

The system shall be implemented using only the Python standard library, requiring no third-party packages to install or run.

**Acceptance Criteria:**

The game runs on a clean Python 3 installation with no package-installation step, and no import resolves to a third-party dependency.

**Means of Compliance:**

Inspection — review the imports and a dependency check (an empty requirements set / `pip list` showing only the standard library) confirms no import resolves to a third-party package; Demonstration runs the game on a clean Python 3 install with no install step. All functionality (game loop, board, rules, AI, and terminal I/O) is built from standard-library modules such as random, sys, msvcrt, termios and tty.

---

### NFU-3 — Responsive input

**Status:** DRAFT | **Functions:** F-7, F-8

**Statement:**

The system shall update the cursor highlight and board display perceptibly immediately - within 100 milliseconds - after each keypress during a human move.

**Acceptance Criteria:**

During a human move on commodity hardware (environment), each keypress that moves the cursor or confirms a cell (stimulus) produces an updated display within 100 ms with no perceptible lag (response measure).

**Means of Compliance:**

Test — a timed test asserts the redraw following a keypress completes within 100 ms on commodity hardware; Demonstration confirms no perceptible lag. The input loop reads one keypress at a time and re-renders synchronously with no blocking work between keypress and redraw.

---

### NFU-4 — Hard-mode move latency

**Status:** DRAFT | **Functions:** F-20

**Statement:**

The system shall compute the hard (minimax) computer move within 1 second on commodity hardware.

**Acceptance Criteria:**

On hard difficulty, from any board position on commodity hardware (environment), each computer move is returned in under 1 second (response measure), including the worst-case empty-board position.

**Means of Compliance:**

Test — a timed test measures the minimax move from representative positions (including the worst-case empty board) and asserts each returns within 1 s; Analysis bounds the game-tree size. The minimax search exploits the small tic-tac-toe game tree (at most a few hundred thousand nodes, far fewer with early terminal cut-offs), keeping evaluation well within the bound; memoisation or alpha-beta pruning may be added but is not required.

---

### NFU-5 — Modularity and testability

**Status:** DRAFT | **Functions:** F-11, F-15, F-16, F-18

**Statement:**

The pure modules (Board, Rules, AI Opponent) shall have no dependency on the CLI and shall be unit-testable without terminal input or output.

**Acceptance Criteria:**

Board, Rules, and AI Opponent can be imported and exercised in unit tests with no terminal interaction, and none of them imports the CLI module.

**Means of Compliance:**

Inspection — review (or an import-linter / dependency test) confirms Board, Rules and AI Opponent do not import the CLI module; Test — they are exercised in unit tests with no terminal interaction. Board and Rules are pure data/functions operating on a board passed in, the AI Opponent depends only on Board and Rules (never the CLI), and all terminal interaction is confined to the CLI module, matching the Logical Design dependencies.

---
