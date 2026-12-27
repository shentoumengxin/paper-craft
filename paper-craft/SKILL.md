---
name: paper-craft
description: Use when writing, drafting, revising, polishing, de-AI-ing, restructuring, or reviewing an academic research paper or any part of one (title, abstract, introduction, method, experiments, related work, limitations, captions, headings), when making or restyling a paper figure, plot, diagram, or table, or when paper text reads as AI-written, stiff, choppy, inflated, or unnatural. Applies to LaTeX (.tex) sources and to ICML, NeurIPS, ICLR and similar submissions. 论文写作, 润色, 改论文, 去AI味, 论文画图.
---

# Paper Craft

## Core principle

Good paper prose is **plain and connected**: ordinary words, concrete subjects, and sentences that tell the reader how each fact bears on the next. Machine drafts miss it in two opposite directions.

- **Inflated**: hype words, filler openers, dashes, staged contrasts, a moral at the end of each paragraph.
- **Flat**: short declarative sentences in a row, one fact each, in the order of the notes. This is what a writer produces when it obeys a clean-prose ban list, so **assume your first draft is flat**.

Fixing word choice cures neither. Both are repaired by deciding the paragraph's point, ranking the facts, and stating the relations between them.

## Every task starts here

1. Read `PAPER_STATE.md` in the paper repository (question, claim, locked terms, claim-evidence matrix, figure palette, approved text). If it is missing and the task is substantive, create it from `templates/PAPER_STATE.md`. Details: `reference/state.md`. For a snippet with no repository, skip the file, take the terms from the author's own notes (one word per concept, the author's word), and say which terms you fixed.
2. Read `voice.md` in this skill directory: the author's standing corrections.
3. Find your task in the table and read that reference file. Load only what the task needs.

| Task | Read | Then |
|---|---|---|
| Decide the claim, narrative, title, section plan, or what experiments the claims need | `reference/story.md` | record the result in `PAPER_STATE.md` |
| Draft any paragraph or section | `reference/prose.md`, then the recipe for your move in `reference/moves.md` | open `library/passages/<CODE>.md`, pick 2 or 3 passages from different papers in the index at its top, and read only those |
| Revise, polish, or de-AI existing text | `reference/revise.md`, `reference/prose.md` | diagnose before editing |
| Put new numbers in, answer "is this good?", continue an approved style, shorten, or update the introduction after the body changed | `reference/revise.md`, section 4 | |
| Make or restyle a figure, diagram, or table | `reference/figures.md` | open the matching reference image in `library/figures/` and use `scripts/paperfig.py` |
| Check a draft before the author or a reviewer reads it | `reference/review.md` | run the skim test |
| List open experiments or problems for a co-author | `reference/review.md`, section 6 | |
| See how an award paper handled a structure or move | `library/README.md` | |

## Drafting loop

For each paragraph:

1. **Point.** Write the one sentence the reader should believe afterwards. If it will not come, the problem is in the story. Say so.
2. **Rank.** Which one or two facts carry the point, which support it, which stay in the table.
3. **Link.** Name the relation between adjacent facts (because, so, but, while, when, although) and let related facts share a sentence.
4. **Order.** Start each sentence from what the reader already holds and end on what is new.
5. **Load.** A claim and its reason share one sentence. The upshot gets a short one. Sentence length follows from what the sentence has to hold, and no length is a target.
6. **Whiteboard.** Rewrite any sentence you would not say aloud to a colleague.

Before and after examples for each step are in `reference/prose.md`. Read them once per session before drafting. Every example in this skill and every library passage teaches an operation or a shape. None of their sentences or phrases goes into the author's paper.

## Rules that hold everywhere

- **Only the author's facts.** Every number, name, mechanism, and citation comes from the author's material. Arithmetic on given numbers is allowed and must be rechecked. A link that the notes imply (what a control rules out, a consequence of a definition) is written and reported as your inference. When a paragraph needs a fact you lack, leave `% TODO(author): ...` and say so.
- **Every supplied fact is accounted for.** A fact you leave out of a draft, because it belongs to another paragraph or to a table, is named in your handover note.
- **One term per concept.** Use the term table in `PAPER_STATE.md` exactly.
- **Smallest sufficient change** when revising. Sentences that pass stay word for word.
- **Claims at the strength of the evidence.** Give the number, the comparison, and the setting.
- A real contrast between two facts of the paper is content and is written as a contrast. A staged contrast against a position nobody holds is removed.
- **No unprompted hedge or weakness.** Write a limitation, caveat, or "further work is needed" only when the task asks for that section, or when the author's own notes state it as a fact. Noticing a possible weakness while drafting something else is not grounds to add a sentence about it into the paper. Raise it to the author, outside the paper text, instead.

## Tools

Run with `python3 <this skill's directory>/scripts/<name>`. On Windows use `py -3`, because `python3` may open the Microsoft Store and print nothing, which looks like a clean result.

| Script | Use |
|---|---|
| `prose_lint.py FILE` | Flags stock phrases (hype words, filler openers, dashes, staged contrasts). The hook on `.tex` edits reports a subset of these as suggestions. It never judges sentence length, rhythm, or logic, and a flagged word that carries the author's scope or a technical meaning stays. |
| `skim.py main.tex` | Prints title, headings, lead-ins, captions: the five-minute reviewer view. |
| `term_check.py PAPER_STATE.md FILES` | Finds drifted terms. |
| `paperfig.py` (import) | One figure style and one locked palette for the whole paper. |

## Before handing anything over

1. Reverse-outline what you wrote: one line per sentence saying what it does. Fix any place where two lines in a row say "another fact".
2. Run `prose_lint.py` on it and rewrite any stock phrase around the fact it stands in for.
3. For a figure: open the rendered PNG and look at it.
4. Check numbers, terms, and citations against the source material.
5. Tell the author what you could not settle, and update `PAPER_STATE.md` or `voice.md` when they decide or correct something.

## Common mistakes

| Mistake | Repair |
|---|---|
| Swapping a flagged word for a synonym | Rewrite the sentence around the fact the word was standing in for |
| Giving every fact its own sentence | Rank, then link |
| Writing to a formula: connectives added to unrelated facts, every paragraph in the same rhythm, sentences sized to a number | Sentence form follows from the content. Go back to the point and the relations between the facts |
| A results paragraph that walks the table | Takeaway, the two or three numbers that prove it, the range, the meaning |
| A method paragraph that names a library, a size, or a threshold | Define the component by what it does, and name the implementation once at the end (M-LEVEL in `reference/moves.md`) |
| Lead-ins that are labels (`Main results.`) on paragraphs that report findings | Make the lead-in the finding |
| Supplying a plausible reason or number the author did not give | `% TODO(author)` |
| Rewriting a paragraph that only needed one sentence moved | Diagnose first (`reference/revise.md`) |
| Polishing sentences when the claim is missing | Go to `reference/story.md` and tell the author |
