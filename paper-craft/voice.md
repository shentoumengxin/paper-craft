# Voice: the author's standing preferences

Read this before writing or revising paper prose or figures. Add an entry when the author corrects something in a way that will apply again (format in `reference/state.md`). This file holds what the author has taught on top of the author's general style rules, if the agent has any.

## Lessons

- **Rule.** Keep prose plain and connected. Clean prose that reads as a list of short facts is a defect to repair, the same as inflated prose.
  **Example.** "Real datasets contain label noise. Web-scraped datasets have noise rates of 5% to 20%. No benchmark evaluates pruning under label noise." → "This rule has been validated on clean-label benchmarks, yet the web-scraped datasets where pruning would save the most compute carry 5% to 20% label noise."
  **Scope.** All paper prose.   (added 2026-12-11, from the baseline evaluation that motivated this skill)

- **Rule.** Never use a term, or refer to the content of a section, before the paper has defined it. Text relies only on what the reader has already read.
  **Example.** In Related Work, "Unlike noise concentration, forgetting scores measure..." → the comparison is made without the term, because the term is defined in Section 3.
  **Scope.** All paper prose, most often the abstract, introduction, background, and related work.   (added 2026-12-26, from the author's correction)

- **Rule.** Do not defend against an objection the reader has not raised. Tell the author about it outside the paper text.
  **Example.** A Related Work paragraph on why label-noise pruning is not active learning → deleted, and mentioned to the author.
  **Scope.** All paper prose.   (added 2026-12-26, from the author's correction)

- **Rule.** Take every reference entry from the official source (arXiv BibTeX export, publisher or proceedings page, DOI record). Change only the citation key and the braces that protect capitals.
  **Example.** An entry written from memory → the entry exported from the proceedings page.
  **Scope.** All bibliography entries, with a full check before submission.   (added 2026-12-26, from the author's correction)
