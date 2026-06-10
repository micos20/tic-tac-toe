# Architectural Dossier — Tic-Tac-Toe

---

## System Description

<!-- What is it? One or two sentences stating what the system does. -->

<!-- What need does it cover? The main problem or gap this system addresses. -->

<!-- Who is it built for? Intended users or audience. -->

<!-- How is it used? Brief usage overview — invocation, integration, or workflow. -->

<!-- References (optional): file paths or URLs with additional detail about the system. -->

---

## Actor/Action & Workflow

### Actors

<!-- Identify every actor that interacts with the system, INCLUDING the system
     itself as an actor. Assign each a short uppercase prefix used for its
     action IDs (must be unique; the system is conventionally "S"). -->

| Actor | Prefix | Description |
|-------|--------|-------------|
| <!-- e.g. Player --> | <!-- P --> | <!-- role / responsibility --> |
| System | S | <!-- the system itself --> |

### Actions by Actor

<!-- One separate numbered list per actor. Number actions within each actor
     using that actor's prefix (P-1, P-2, … ; S-1, S-2, …). An action is
     something that actor does when interacting with the system. -->

**<!-- Actor name --> (<!-- PREFIX -->):**

| # | Action |
|---|--------|
| <!-- P-1 --> | <!-- action this actor performs --> |

**System (S):**

| # | Action |
|---|--------|
| S-1 | <!-- action the system performs --> |

<!-- Add one Workflow subsection per distinct processing path.
     Reference actions by their actor-prefixed IDs (e.g. S-1, P-2). -->

### Workflows

#### Workflow 1 — <!-- name, e.g. "Read from data stream" -->

<!-- Describe each stage of the workflow as a numbered step. -->
<!-- Stage 1 → Stage 2 → ... → Return result -->

---

## Logical Design

<!-- Style-agnostic component diagram: the logical modules and their relationships.
     No assumed architectural style (the style is decided in its own section below).
     Rendered from the .puml source file. -->

![Logical Design](diagrams/logical_design.svg)

<!-- Source: architecture/diagrams/logical_design.puml
     Diagram type: component diagram (@startuml / @enduml)
     Edit the .puml file, then run export_puml.py to refresh the SVG.
     Every module box carries a <<N>> coupling badge (inbound + outbound dependencies). -->

### Coupling Summary

<!-- Recompute whenever connectors change. Coupling index = inbound + outbound
     (a cyclic A<->B contributes 2, matching the module's <<N>> badge in the diagram).
     Flag any module with index > 12 for rework (merge tightly-coupled modules, or
     split the over-connected one). -->

| Module | Inbound | Outbound | Coupling index | Status |
|--------|---------|----------|----------------|--------|
| <!-- name --> | 0 | 0 | 0 | OK |

<!-- Status: "OK", or "⚠ review (>12)" when the coupling index exceeds 12. -->
<!-- Cyclic dependencies (if any): list each A <-> B pair and the plan to break it. -->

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
| F-1 | <!-- label --> | <!-- module --> | |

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
Then open http://localhost:8080

> Source files: `architecture/requirements/*.sdoc`
> After editing requirements, regenerate the Markdown preview (see the command at the top
> of `dossier-references/requirements.md`), then stage `architecture/dossier-references/requirements.md`.

---

## Architectural Style

<!-- The architectural style chosen for this system. No style is assumed by default —
     it is decided here, after the logical design, functional breakdown, and requirements
     are known, and it drives the Physical Design below.
     See the skill's references/architecture-styles.md for the catalog of styles. -->

**Chosen style:** <!-- e.g. monolithic | layered | pipeline / data-flow | service-based | microservices | event-driven | plugin / microkernel -->

<!-- Why it fits: tie the choice to the functional breakdown and the non-functional
     requirements (scale, distribution, modularity, latency, team/deployment needs). -->

<!-- Alternatives considered: list 1–2 other styles and why they were not chosen. -->

---

## Physical Design

*Diagrams will be added as exports from `architecture/diagrams/` once the module structure stabilises. The Physical Design realises the architectural style chosen above.*

<!-- Add image links here as implementation progresses:
     ![Module Layout](diagrams/physical_design.svg) -->
