# Review before the author sees it, and before submission

Three checks, cheapest first. Each one simulates a reader, because the writer cannot see their own gaps.

## 1. Skim test (5 minutes of a reviewer's attention)

A reviewer forms a first opinion from the title, headings, bold lead-ins, and captions. That view alone should carry the argument.

```bash
python3 <skill directory>/scripts/skim.py main.tex     # follows \input and \include
```

Read the printed skim view and answer from it alone: What is the question? What is the mechanism or method? What is the main result? What did the controls show? Every answer you cannot give marks a heading or lead-in that is a label where it should be a claim.

For an independent read, hand the skim view to a fresh subagent that has seen nothing else and ask those four questions. Compare its answers with the claim in `PAPER_STATE.md`.

## 2. Cold read (one section)

Give a fresh subagent only the section text and ask it to report, without suggesting fixes:

1. The point of each paragraph in one line.
2. Every place it had to re-read, and what it was unsure about.
3. Every term used before it was defined, and every term that seems to name the same thing as another term.
4. Every claim for which it saw no evidence or pointer.

Its paragraph points are a reverse outline. Compare them with what you intended. Where they differ, the text is wrong, not the reader.

## 3. Claim audit

Walk the claim-evidence matrix in `PAPER_STATE.md` against the manuscript.

- Every contribution in the introduction ends with a pointer (section, figure, table) that exists and shows what the sentence says.
- Every number in the abstract and introduction matches the table it comes from. Grep for each one.
- Every figure and table is referenced in the text at the point where its claim is made.
- `python3 scripts/term_check.py PAPER_STATE.md main.tex` finds no drifted terms.
- `python3 scripts/prose_lint.py sections/*.tex` is clean or every remaining finding is deliberate.

## 4. The reviewer's questions

Answer each with a location in the paper. "Not addressed" is an acceptable answer to give the author. A vague one is not.

**Any paper**

1. Can the scientific question be stated in one sentence, and could the evidence have contradicted the answer?
2. Are scope, assumptions, and non-goals stated within the first three pages?
3. For the one or two alternative explanations a reviewer would raise first, is there a control?
4. Are costs reported next to gains (compute, latency, utility lost, annotation)?
5. Are baselines run under one protocol, or are differences in protocol disclosed?
6. If a metric relies on a model judge or an automatic classifier, is its error rate measured against humans and reported?
7. Is there a failure case or a boundary condition, with its cause?
8. Do all figures share fonts, colors, and names? Does each caption start with its takeaway?
9. Is each coined term defined once and used unchanged?
10. Has every intensifier been replaced by a number or removed?

**Method or mechanism paper, additionally**

11. Does the method section run obstacle → requirement → insight → mechanism?
12. Does an ablation tie the gain to the stated insight, with a sweep where the claim implies monotonicity?
13. If a mechanism was diagnosed, is the diagnostic quantity re-measured after the fix?

**Defense paper, additionally**

14. Is there an adaptive attack by an attacker who knows the defense, with its budget stated?
15. Is over-blocking measured on benign inputs and shown beside attack success?
16. Does the evidence rule out a false sense of security, such as masked gradients or an evaded probe?
17. Is each failure placed inside or outside the stated threat model?

**Benchmark paper, additionally**

18. What shows that the benchmark measures the stated capability, and that shortcuts do not solve it?
19. Does it separate systems that are known to differ?

## 5. Report format

Return a short list ordered by how much each item threatens acceptance. For each: what is wrong, where, and the smallest fix (rewrite, add a pointer, weaken the claim, or run an experiment). Mark which items are the author's decision.

## 6. A list of open problems for a co-author

Someone who has not read the draft should be able to act on each item. Order the items by how much they threaten a claim. Every item has these five parts:

| Part | Content |
|---|---|
| Problem | what is missing or inconsistent, with the location |
| Claim at stake | the sentence in the paper that depends on it, or `[sentence, section]` for the author to fill in when you do not have the paper |
| Kind of work | send a file, recompute from existing logs, run again, or decide |
| What to deliver | the exact table, file, or setting, with the version and the baseline |
| What each outcome means | if the result is A, the claim stays; if it is B, the claim changes to ... |

The last part is written before the result is known, so the claim follows the result and not the other way round.

> **The gain on unseen classes rests on an older checkpoint.** *Claim:* "The gain carries over to unseen classes" (Section 5.2). *Work:* run again, about 40 runs. *Deliver:* accuracy on the 20 unseen classes with the final model, against random pruning at the same keep rate. *Outcomes:* a similar gain keeps the sentence; no gain limits it to the training classes.
