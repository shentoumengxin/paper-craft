# Revising existing text

The author has text and wants it better: polish, "de-AI", tighten, fix flow, respond to a co-author. The rule is diagnose first, then make the smallest change that fixes the diagnosed problem.

## 1. Diagnose from the top down

Check the levels in this order and stop at the first one that fails. A fix at a higher level usually dissolves the problems below it.

| Level | Question | If it fails |
|---|---|---|
| 1. Point | Can you state the paragraph's point in one sentence, and does the paragraph's first sentence state it or set it up? | Tell the author what the point seems to be and what is in its way. Propose a reordering. |
| 2. Logic | Reverse-outline: one line per sentence. Does each line follow from the one before? Is a step missing? | Name the missing step. Add it only when it follows from what is given; otherwise ask. |
| 3. Hierarchy | Do the facts that carry the point sit in main clauses, and is reference material kept out of the way? | Re-rank (see `prose.md`, operation 2). |
| 4. Cohesion | Does each sentence start from something already known? Are relations between facts named? | Reorder within sentences. Add the connective. |
| 5. Rhythm | Inflated or flat? Read it aloud. | Apply the matching repair below. |
| 6. Surface | Terms, tense, articles, LaTeX. | Fix silently and list in the log. |

State the diagnosis to the author in one or two sentences before showing the revision. "The paragraph is clean at the sentence level, but its point arrives in sentence five and sentences two to four are setup the reader cannot yet place" is a diagnosis. "Improved flow and clarity" is not.

## 2. Which kind of bad is it?

| | Inflated draft | Flat draft |
|---|---|---|
| Repair | Delete filler and intensifiers. Replace each claim-shaped phrase with the fact behind it, or cut it when no fact exists. Turn staged contrasts into affirmative statements. | Find the point. Join facts that are related, naming the relation. Demote reference facts into clauses or cut them. Add the short sentence that says the upshot. |
| Risk while repairing | Cutting until the paragraph is flat | Padding until it is inflated |
| Leave alone | Sentences that are already plain and correct, in particular definitions and equation sentences | Labelled setup items (*Datasets.* *Baselines.*), which are meant to be terse |

Repair a flagged word by rewriting the sentence around its claim. "We leverage X" does not improve by becoming "we utilize X" or "we harness X". Ask what is done with X and say that.

## 3. Minimal-change protocol

1. Keep every sentence that passes the diagnosis, word for word. Authors notice when approved wording drifts, and co-authors diff the file. Definitions and equation sentences almost always pass. In a flat draft the sentences pass one by one and fail together, so joining them rewrites most of them. That is the repair, and every fact and number still survives it.
2. Keep all technical content: symbols, numbers, citations, labels, claims, hedges that encode real uncertainty. If a claim looks unsupported or wrong, flag it. Do not quietly strengthen, weaken, or delete it.
3. Keep the author's terms. Check `PAPER_STATE.md` for the term table before changing any noun.
4. Do not convert prose to lists or lists to prose unless the diagnosis calls for it. Formatting follows the paper: add a bold lead-in only when the paper's other finding paragraphs have one. When you cannot see the rest of the paper, keep the original formatting and offer the lead-in in the log.
5. Preserve LaTeX exactly: commands, macros, `~`, labels, math.
6. When a replaced passage is rewritten, the old wording goes away completely. Do not leave both versions.

A deletion needs a reason too. The usual legitimate one is that a sentence makes an empirical claim in a place with no evidence for it, such as a method paragraph that ends by announcing how well the method works.

A fact never leaves a paragraph silently. When a fact belongs in another section, move it only if the author has asked for restructuring, and say where it went. Otherwise demote it to a clause and raise the move under "For the author".

A word the lint flags may be carrying the author's claim. Scope words (only, exclusively, all, never) state how far a claim reaches. Keep the word, and when the scope looks too wide for the evidence, ask the author for a citation or a narrower claim.

## 4. Requests that are not a revision

These have their own return format, given with each request. Section 5 does not apply to them.

**"Put the new numbers in."** The words belong to the author, so the edit is to numbers only.

1. Replace every number, including numbers written as words ("twice" becomes "1.6 times").
2. Where the new numbers make a sentence false, keep the author's words, insert the numbers, and wrap the sentence in a visible mark such as `\textcolor{red}{[...]}`.
3. In the message, list each marked sentence with the reason and one proposed wording. The author chooses. A new data point that the old sentence has no place for goes into the proposed wording.

> "The gain grows with the keep rate, from 1.2 points at 30\% to 3.4 at 70\%", when the new values are 2.0 and 1.7 → `\textcolor{red}{[The gain grows with the keep rate, from 2.0 points at 30\% to 1.7 at 70\%.]}`, and in the message: "No longer grows. Proposed: *The gain is similar at both keep rates (2.0 and 1.7 points).*"

**"Is this sentence good?" or "What should change?"** Answer first: yes or no, and the reason in one or two sentences. Then give the wording you recommend and every other place that has to change with it. The file stays as it is until the author agrees.

**"Continue the way this paragraph is written."** Take from the approved passage its level of detail, its density, its vocabulary, and the habit of giving a reason before a step. Choose the opening from what the new passage has to say (see M-MOTIV in `moves.md` for a need that was already given). A reader who sees both passages finds no sentence frame used twice.

**"This is too long."** Cut in this order, and name what you cut: what the next section says again; steps of the implementation; remarks about scope that answer a question nobody has asked yet; the sentence that sums up the paragraph. Material worth keeping goes to an appendix pool file.

**"The body has changed, so update the introduction."** The settled body decides. Follow its chain of reasoning and its words, and drop every name that the body does not use.

## 5. What to return

1. **Diagnosis**, one or two sentences, naming the level.
2. **Revised text**, ready to paste.
3. **Change log**, short: what changed and why, grouped by reason. Say explicitly which sentences were kept unchanged.
4. **For the author**: open questions that the text cannot settle (an undefined quantity, a claim that needs a citation or a narrower scope, a missing reason). These are often the most valuable part of the revision.

Match the language of the log to the language the author is using with you.

When the author asks for a narrower deliverable (for example a file with the paragraph and a change log), keep all four parts and fold the diagnosis and the questions into the log, diagnosis first.

## 6. Worked example: a flat paragraph with a buried point

Original:

> We train on 4 datasets. We use 3 seeds. Table~4 shows the ablation. Removing the disagreement score reduces accuracy by 5.8 points. Removing class weighting reduces accuracy by 0.7 points. Removing both reduces accuracy by 6.1 points. The disagreement score is computed from 500 trusted examples. Class weighting matters more on long-tailed datasets. On the long-tailed dataset it contributes 2.9 points.

Diagnosis: level 1 and 3. The point (the disagreement score accounts for nearly all of the gain, and class weighting matters only under a long tail) never appears, and setup facts sit between the reader and the result.

Revised:

> \textbf{The disagreement score accounts for nearly all of the gain.} Removing it costs 5.8 of the 6.1 points lost when both components are removed, whereas removing class weighting alone costs 0.7 points (Table~4, mean over four datasets and three seeds). Class weighting earns its place on long-tailed data, where it contributes 2.9 points.

Log: stated the takeaway as a lead-in, which the paper's other result paragraphs also use; joined the three ablation numbers into one comparison; moved datasets and seeds into the table pointer; kept all numbers. The author had asked for restructuring, so "The disagreement score is computed from 500 trusted examples" moved out to the method section. For the author: confirm that sentence already appears there.

## 7. Worked example: knowing when to stop

Original:

> For a batch of $N$ image pairs we minimize $\mathcal{L} = -\frac{1}{N}\sum_{i} \log \frac{\exp(z_i^\top z_i^{+}/\tau)}{\sum_{j} \exp(z_i^\top z_j/\tau)}$, where $z_i^{+}$ is the embedding of the second view of image $i$ and $\tau$ is a temperature. All embeddings are normalized to unit length before the loss is computed.

Diagnosis: passes every level. Return it unchanged and say so. Changing "are normalized" to "we normalize" is a preference, and preferences are not repairs.
