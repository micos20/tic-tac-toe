# Tic-Tac-Toe

<!-- BEGIN architecture:design (managed by bootstrap.py — edits inside this block are overwritten) -->
## Architecture & Requirements Workflow

This project is driven by the **`architecture:design`** skill. The `architecture/` directory
holds the single source of truth: a living **dossier**, **requirements** (StrictDoc `.sdoc`),
and **diagrams**. Consult and update these artifacts as part of normal work — they are not
write-once documentation.

### Which flow to use

- `/architecture:design bootstrap` — (re)create the scaffold, config, git repo, and StrictDoc server. Idempotent.
- `/architecture:design from scratch` — interactive guided session: answer questions, the skill drafts each artifact.
- `/architecture:design from code` — derive the dossier, requirements, and diagrams from the existing codebase.
- `/architecture:design from design` — fill in the remaining artifacts from a partially-written dossier.
- `/architecture:design validate` — cross-check the architecture against the code and report deviations.

### Artifacts — do not hand-edit generated output

- `architecture/architectural_dossier.md` — design doc: System Description, Actors/Workflows, Logical Design (with per-module coupling), Functional Breakdown, Requirements, Architectural Style, Physical Design.
- `architecture/requirements/*.sdoc` — `FUN-` (functional), `NFU-` (non-functional), `INT-` (interface) requirements.
- `architecture/diagrams/*.puml` — **edit the `.puml` source**, then export the SVG via the skill; never edit `.svg` files or the generated `requirements.md` preview by hand.

### Coding rule — requirement traceability

Implementation code **must be annotated with StrictDoc `@relation` markers** that reference the
requirement UID(s) it satisfies. This project enables `REQUIREMENT_TO_SOURCE_TRACEABILITY`, so
these markers light up the requirement-to-code links in the StrictDoc server.

Use the UID (`FUN-N` / `NFU-N` / `INT-N`) from `architecture/requirements/*.sdoc`, with the host
language's comment prefix (`#` for Python, `//` for C/JS/Java, etc.):

- **Single line:**
  ```python
  # @relation(FUN-1, scope=line)
  return parse(stream)
  ```
- **A range / block:**
  ```python
  # @relation(FUN-3, scope=range_start)
  def renumber(cards):
      ...
  # @relation(FUN-3, scope=range_end)
  ```
- **A whole function, class, or file:** use `scope=function`, `scope=class`, or `scope=file`
  in the entity's leading comment/docstring, e.g. `# @relation(INT-2, scope=function)`.

Use `@relation` (the legacy `@sdoc` marker is deprecated). A single code element may carry
several markers if it satisfies more than one requirement.

### Keeping code and architecture in sync

- New or changed behaviour → **add/update the requirement first** (`.sdoc`), then implement it and add the `@relation` marker(s).
- After editing any `.sdoc`, regenerate the requirements preview (the `architecture:design` skill runs `generate_requirements_md.py`) and stage both files together.
- When a requirement reaches `IMPLEMENTED`, ensure at least one `@relation` marker in the code references it.
- Run `/architecture:design validate` periodically to catch drift between the code and the requirements.
<!-- END architecture:design -->
