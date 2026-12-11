# Library

Reference material from award-winning and oral papers at ICML, ICLR, and NeurIPS (2025 to 2026). Consult it actively: before writing a move, read how several papers did the same move.

| What | Where | Use it for |
|---|---|---|
| Verbatim passages by rhetorical move | `passages/<CODE>.md` | Calibrating register and shape before drafting. Codes are listed in `reference/moves.md`. |
| Per-paper archetype, claim, heading skeleton, prose habits | `papers.md` | Choosing an argument shape and a heading system. |
| Reference figures | `figures/`, index in `figures/INDEX.md` | Choosing a figure form. Open the image before drawing. |
| Corpus statistics | `corpus-stats.md` | What "natural" measures as. |

## How to use passages without overfitting

1. Each passage file opens with an index. Pick two or three rows from **different** papers, preferably different argument shapes, and read only those passages.
2. Note what they have in common. That shared structure is the lesson. What is particular to one paper is that paper's content.
3. Close the file and write from your own notes.

Never reuse a sentence, a coined term, or a distinctive phrase from the library. Never imitate one paper's structure wholesale. The passages are their authors' text, kept here for private study.

The passages are real prose and contain habits this author avoids (an occasional "It is important to note that", a "rather than", a dash). Learn structure and register from them. Where a passage and `voice.md` disagree on a surface habit, `voice.md` wins.

## Argument shapes in the library

| Shape (see `reference/story.md`) | Papers |
|---|---|
| A. Diagnose, then fix | shallow-safety, flexibility-trap, alphaedit |
| B. Challenge a consensus | rlvr-capacity, lost-in-conversation |
| C. Mismatch, then principled design | collabllm, davinci-dev |
| D. Measurement under a stated model | autoadvexbench, sandbox-escape, cybergym, artificial-hivemind, obfuscation-atlas |
| Large controlled study that isolates a mechanism | gated-attention, learning-dynamics |
| Theory with an application | polar-express |
| Position | agent-security-systems |

`papers.md` lists the papers that have verified passages. Three papers in the table have a PDF and no passages yet: davinci-dev, lost-in-conversation, artificial-hivemind. Read their PDFs directly when you need them, or add them with the steps below.

## Source PDFs

The PDFs are in `/home/zzh/HKUST/Writing Guideline/icml2027_paper_study/papers/` and `/home/zzh/HKUST/Writing Guideline/iclr best paper/`. Read a PDF page with the Read tool when you need a layout or a figure in context.

## Adding a paper

1. Convert it: `pdftotext paper.pdf raw/text/<id>.txt`.
2. Give a subagent `EXTRACTION_BRIEF.md` with the id and the text path (replace `<TEXT_DIR>` and `<RAW_DIR>` with `library/raw/text` and `library/raw`). It writes `raw/<id>.json`.
3. Add `"<id>": "<absolute path of the text file>"` to `sources.json`, then run
   `python3 scripts/build_library.py --raw library/raw --sources library/sources.json`.
   The script keeps only passages found verbatim in the source and rebuilds `passages/` and `papers.md`.

Pick papers for how well they are written, and spread them across argument shapes and subfields. A library dominated by one topic teaches that topic's habits.
