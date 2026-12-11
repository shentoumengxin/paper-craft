# Skills: Paper Craft

[中文介绍](./README_zh.md).

A full-chain skill for writing, revising, and figuring out ICML/NeurIPS/ICLR-style papers with an agent: an instruction layer, a worked-example library drawn from award-winning papers, a prose linter, and a figure-styling module.

## Repository overview

One skill package: `paper-craft/`

- `SKILL.md`: router. Core principle (plain and connected prose, not inflated, not flat) and a task table pointing to the files below.
- `reference/`: `prose.md` (six drafting operations with worked examples), `moves.md` (recipe per rhetorical move: abstract, gap, insight, related work, limitations, captions, ...), `story.md` (narrative shapes, claim-evidence matrix), `revise.md` (diagnose-then-minimal-change protocol for polishing or de-AI-ing existing text), `figures.md` (claim-to-chart-form table, render loop), `review.md` (self-review checklist), `state.md` (how to use the per-paper state file).
- `library/`: exemplar material from 13 award-winning or oral ML papers (2025-2026) and 20 reference figures. `passages/<CODE>.md` holds verbatim, source-checked excerpts per rhetorical move with an index; `papers.md` lists the source papers; `corpus-stats.md` has measured sentence-rhythm statistics; `figures/` holds the reference images. See the attribution note below and in `library/README.md`.
- `scripts/`: `prose_lint.py` (flags stock AI phrases; a PostToolUse hook variant for Claude Code), `paperfig.py` (one matplotlib style and a locked color palette for a whole paper), `skim.py`, `term_check.py`, `session_context.py`, `build_library.py` (rebuilds `library/passages/` from raw extraction files, verifying every passage against its source text).
- `templates/PAPER_STATE.md`: per-paper memory (question, claim, term table, claim-evidence matrix, figure palette, decisions).
- `voice.md`: standing author corrections, carried across papers.
- `examples/`: one worked figure example.

Typical use cases:

- Drafting or revising an Introduction, Method, Experiments, Related Work, Limitations, or Conclusion section
- Fixing prose that reads as a flat list of facts or as inflated AI-speak
- Making or restyling a paper figure with a consistent, locked color palette across the paper
- Writing figure and table captions
- Pre-submission self-review

## Attribution

`library/` contains short excerpts and figures drawn from 13 published papers (ICML, ICLR, NeurIPS, 2025-2026), kept to calibrate an agent's prose register and figure choices. `library/papers.md` lists every source paper by id, title, and venue. These excerpts and figures remain the copyright of their original authors; see the note in `LICENSE` and in `library/README.md` for how they are meant to be used (read two or three for calibration, never reused verbatim in a paper).

## Installation

Assume you are in the repository root.

### Claude Code

Global:

```bash
mkdir -p "$HOME/.claude/skills"
cp -R paper-craft "$HOME/.claude/skills/"
```

Project-level: copy into `.claude/skills/` instead. Claude Code picks it up automatically from the description (writing, revising, de-AI-ing, or figuring a paper). For the full effect (automatic routing, a prose-lint hook on `.tex` edits, session-start reminders), also see `paper-craft/reference/state.md` and the rule/hook snippets described there.

### Codex, Antigravity, and other agents that read `~/.agents/skills`

```bash
mkdir -p "$HOME/.agents/skills"
cp -R paper-craft "$HOME/.agents/skills/"
```

Codex also reads `~/.codex/skills/` directly; copy it there too if your installation does not pick up `~/.agents/skills`.

### Gemini

```bash
mkdir -p "$HOME/.gemini/skills"
cp -R paper-craft "$HOME/.gemini/skills/"
```

## License

This project (the instructions, scripts, and templates) is licensed under the MIT License. See [LICENSE](./LICENSE) for the separate note on `library/`'s source material.
