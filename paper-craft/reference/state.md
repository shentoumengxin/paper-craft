# Memory: what persists between sessions

A paper is written over weeks and many sessions. Three stores keep those sessions consistent. Each holds one kind of thing.

| Store | Where | Holds | Read | Write |
|---|---|---|---|---|
| Paper state | `PAPER_STATE.md` at the root of the paper repository | this paper's question, claim, term table, claim-evidence matrix, figure palette, decisions | at the start of every writing task | when the author decides something about this paper |
| Voice | `~/.claude/skills/paper-craft/voice.md` | the author's standing preferences about prose and figures, valid for every paper | at the start of every writing task | when the author corrects your writing in a way that will apply again |
| Agent memory | the session's memory directory | where things are, and how the author wants to work | automatically | per the memory rules of the session |

Numbers and results belong in the paper and its state file. Agent memory records only where to find them.

## Paper state

If the repository has no `PAPER_STATE.md`, create it from `templates/PAPER_STATE.md` the first time you do substantive work on the paper. Fill in what the manuscript and the author already tell you, mark the rest `TODO(author)`, and show the author the four story lines for confirmation. When the file is created from a partial task (one figure, one section), a story line you infer from that material is written with the prefix `proposed:` until the author confirms it. The palette and term tables can be filled at once, because figures and text need them immediately.

Update it in the same turn in which something is decided:

- The author accepts or rewords the claim → update the story lines.
- A term is coined, renamed, or retired → update the term table. A retired term goes into the "do not use" column of its replacement.
- A new method or baseline appears in any figure → add it to the palette table before plotting.
- The author approves a paragraph or a figure → add it to the approved list, so later sessions leave it alone.
- An experiment lands or is cut → update the matrix row.

When something is replaced, remove the old entry. The file describes the paper as it is now.

## Voice

Add an entry when the author corrects your prose or a figure and the correction is a preference that will recur. One entry per lesson:

```markdown
- **Rule.** <what to do, stated positively>
  **Example.** <the phrase you wrote> → <what the author wanted>
  **Scope.** <where it applies: all prose / captions / figures / a venue>   (added YYYY-MM-DD)
```

Record the author's words and an example. Do not record one-off edits, and do not generalize a single correction into a broad rule. If you cannot tell whether a correction is a standing preference, ask once.

Before adding, check for an entry that already covers it and edit that one.

## Session start

In a directory with `PAPER_STATE.md`, the SessionStart hook prints the story lines, the term table, and the open TODOs. Treat that printout as a pointer and read the file itself before writing.
