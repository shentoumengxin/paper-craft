# Paragraph recipes by rhetorical move

A paper is a sequence of moves. Each move has a job and a shape. Find the move you are writing, read its recipe, then read two or three real passages for the same move from **different** papers in `library/passages/<CODE>.md` before drafting. The recipes give the shape. The passages give the register.

The examples below are invented and cover unrelated topics on purpose. Copy the shape and never the wording.

## Contents

- Front matter: ABS, I-OPEN, I-GAP, I-INSIGHT, I-CONTRIB, SCOPE
- Setup: SETUP, DEF
- Method: M-LEVEL, M-MOTIV, M-EQ, M-REMARK
- Experiments: E-SETUP, E-MAIN, E-FINDING, E-CONTROL, E-MECH, E-EXCEPT
- Back matter: RW, LIMIT, CONCL
- Connective tissue: CAP-FIG, CAP-TAB, headings and lead-ins, TRANS, PLAIN

---

## Front matter

### ABS — abstract

Job: let a reader outside the subfield repeat the paper's claim after one reading.

Shape: (1) the setting and what people currently assume or do, one or two sentences; (2) what is wrong or unknown; (3) what this paper does or finds, as a claim; (4) the evidence, with the two or three numbers that matter and what they are compared against; (5) what follows from it. Optionally (6) one plain-language sentence that restates the finding in everyday words.

Checks: within the venue's abstract limit. No citation, no undefined acronym, no "novel". Each sentence could be understood without the paper.

> Data pruning promises full-dataset accuracy from a fraction of the data, and its standard recipe keeps the examples that are hardest to learn. We show that this recipe fails on noisy data, because mislabeled examples are also hard to learn. At a 10\% noise rate, the hardest 30\% of ImageNet contains 71\% of all mislabeled examples, and models trained on it fall 6.3 points below random pruning. [...] Put simply, pruning by difficulty keeps the mistakes.

### I-OPEN — introduction opening

Job: make the reader care within three sentences.

Shape: start from the phenomenon, the promise, or the practice that the paper is about, stated concretely. Reach the tension by the end of the paragraph.

Avoid opening with a definition of the field ("X models are models that...") or with growth of interest ("Recent years have witnessed..."). The reader of this venue knows what the field is.

> Retrieval systems are tuned on one index and then served on another. Between the benchmark and production, the index is compressed, often by a factor of ten or more, and the recall reported in papers is measured before that step.

### I-GAP — the gap or broken assumption

Job: show that something people rely on has not been checked, or fails.

Shape: what current work assumes or measures → the condition under which that stops holding → why the mismatch matters → the open question, stated so it can be answered by an experiment.

The gap is a contrast between two facts. Write it as one sentence joined by *but*, *yet*, or *while*, with both facts concrete.

> This rule has been validated on benchmarks whose labels are clean, yet the web-scraped datasets where pruning would save the most compute carry 5\% to 20\% label noise.

Failure: a gap that only says nobody has done it ("no prior work studies X"). State what goes wrong because nobody has.

When the gap paragraph is the first paragraph you write (no opening paragraph precedes it), give the setting one clause or one sentence, with its acronym and citations, and move on to the gap.

### I-INSIGHT — what this paper finds or does

Job: deliver the answer to the gap.

Shape: a short sentence that states the finding in plain words → the key evidence in one sentence → the name of the concept, if you coin one → what this lets you do (the method), as a consequence of the finding.

The key-insight sentence says who does what to what, and what follows. A sentence that only gives the idea a name postpones it. Right after it comes the consequence that a skeptic would not expect, often an "even if".

> *Before.* Our key insight is that label agreement is a pruning surface.
>
> *After.* Our key insight is that a pruning method can discard label noise by asking whether similar examples agree. Even if it misjudges some hard examples, it loses only a few clean images, whereas ranking by loss keeps the noise.

The method arrives as a consequence. "Because the failure comes from A, fixing A should fix it. We do so by..." When the method has its own paragraph, this one ends on the finding or on the name.

> We measure it, and find that pruning selects the noise. [evidence sentence] We call this effect \emph{noise concentration}. Because the effect arises from ranking by a single difficulty score, it disappears when the score is computed against a small trusted subset, which is the basis of our method.

### I-CONTRIB — contributions

Job: tell the reviewer what to check, and where.

Shape: two to four items. Each item is a claim with its evidence pointer (section, figure, or table). Start each with the finding or the artifact and keep "We propose" for at most one.

> \textbf{Noise concentration.} Difficulty-based pruning retains mislabeled examples at 2.4 times their base rate, across four scoring rules and three datasets (Section~3, Figure~2).

### SCOPE — what the paper covers and excludes

Job: stop a reviewer from rejecting the paper for a claim it never makes.

Shape: what is in scope and under which assumptions → what is out of scope, named neutrally → where the boundary matters. Three to five sentences, stated as facts about the study.

> We study instance-dependent label noise at rates up to 20\%. We do not address adversarially planted labels, which need a threat model that this paper does not provide.

---

## Setup

### SETUP — problem formulation, notation, threat model

Job: fix the objects, symbols, and assumptions that every later section uses.

Shape: the object of study in words → its notation → the goal as a quantity → the assumptions, each with one clause of justification. For a threat model use labelled paragraphs: *System setting.* *Adversary capabilities.* *Security goal.* *Trust assumptions.* *Out of scope.*

Introduce only notation that reappears at least twice. Define each symbol in the sentence where it first appears.

### DEF — naming a concept

Job: give the paper's central idea a handle the reader will remember.

Shape: show the phenomenon first, then name it, then say what the name does and does not cover. Use everyday words. Coin at most three terms in a paper, and build them as a family when they are related (a failure, its cost, its fix).

After naming, use exactly that term every time. Record it in `PAPER_STATE.md`.

---

## Method

### M-LEVEL — the method stands above its implementation

Job: make the idea the contribution, so that a reviewer who dislikes one implementation has not touched the method.

Shape: what the component must achieve and why the obvious ways fall short → the component, defined in words by what it does → why that is enough → **one** closing sentence that names the implementation and points to the appendix.

M-LEVEL sets the shape of the whole subsection, and M-MOTIV its opening. There is no passage file for this code, so read `M-MOTIV.md`.

Everything that belongs to the implementation goes to the appendix: the named algorithm or library, sizes, thresholds, data layout, worked code. A condition in symbols stays inline unless later text cites it by number.

When the implementation gives less than the definition promises (an approximation, a tolerance, a sample), the definition states the weaker promise in words: "finds most mislabeled examples", not "finds the mislabeled examples".

Two tests before you hand it over:

- **Swap.** Replace the implementation with a different one. Every sentence before the closing sentence is still true.
- **Role.** For each property or concept, name the later argument that uses it. One with no such argument leaves the paragraph and is named in the handover note. Properties that pass appear inside the argument, not as a numbered list.

> *Before.* We embed each image with CLIP ViT-L/14, store the 768-dimensional vectors in an index with 4096 lists, and mark an image as mislabeled when fewer than 3 of its 10 nearest neighbors share its label. The score is (1) bounded, (2) symmetric, and (3) parallelizable.
>
> *After.* A mislabeled example and a hard one both produce high loss, but only the mislabeled one disagrees with the examples that resemble it. We therefore score an example by how far its label departs from the labels of its neighbors. Any representation that places similar examples together can supply the neighbors, and Appendix B describes ours.

### M-MOTIV — why this component exists

Job: make the design look like the consequence of an obstacle.

Shape: **obstacle** (what goes wrong without the component, with evidence or a pointer to it) → **requirement** (what any fix must satisfy) → **idea** (the observation that makes a fix possible) → **mechanism** (what the component does, one sentence, details follow).

> A single difficulty score cannot separate hard examples from mislabeled ones, since both produce high loss (Section~3). A usable score must therefore draw on a signal that differs between the two. Label noise supplies one: a mislabeled example disagrees with its nearest clean neighbors, while a hard example does not. We score each example by this disagreement.

Failure: opening with "We propose a module that...". The reader does not yet know why a module is needed.

Motivate each need once. When an earlier section already gave the need (a list of requirements, the threat model), the opening sentence is the action plus a pointer to that section, and the paragraph goes straight to what is done.

> *Before.* Label noise harms training, and classes differ in how noisy they are. A pruning method therefore needs to know the noise rate of each class. We estimate it from a small relabeled sample.
>
> *After.* We estimate the noise rate of each class (Section 3.2) from a small relabeled sample.

### M-EQ — the equation sandwich

Job: let a reader who skips the algebra still follow the argument.

Shape: one sentence saying what the equation is for → the equation, with every symbol defined in the same sentence or the next → one or two sentences reading the equation back: what happens at the extremes, or which term does what.

> To keep clean but rare classes from being pruned, we weight each score by inverse class frequency:
> \[ s_i = d_i \cdot (n_{y_i}/N)^{-\alpha}, \]
> where $d_i$ is the disagreement score of example $i$, $n_{y_i}$ is the number of examples with its label, and $N$ is the dataset size. With $\alpha = 0$ the weight vanishes and $s_i$ reduces to $d_i$. As $\alpha$ grows, examples from small classes are retained first.

### M-REMARK — answering the objection early

Job: remove the doubt that would otherwise occupy the reader for the rest of the section.

Shape: name the concern as the reader would phrase it → answer it in one or two sentences → point to the evidence. Label it *Remark.* or pose it as a short question.

> \textbf{Does the trusted subset need to be large?} No. The score changes by less than 2\% once the subset exceeds 500 examples (Appendix~C).

---

## Experiments

### E-SETUP — experimental setup

Job: let the reader judge and reproduce the comparison.

Shape: labelled short paragraphs: *Datasets.* *Models.* *Baselines.* *Metrics.* *Implementation.* Each says what was used and, in one clause, why it is the right choice. Full hyperparameters go to the appendix with a pointer.

This is the one place where short labelled items serve the reader better than connected prose.

### E-MAIN — commentary on the main result

Job: tell the reader what the table shows that they should remember. The table already holds the numbers.

Shape: **takeaway** as a bold lead-in sentence → the comparison that proves it, with two or three numbers and the table pointer → the **range** across models or datasets, weakest case included → what the result means for the paper's claim.

The weakest case is a number like the others. Give it as the low end of the range, in the same sentence as the high end. The table must show its interval; if the interval is missing there, add it to the table. Tell the author when that interval includes zero. The weakest case gets a sentence of its own when you know its cause (E-EXCEPT). The lead-in claims only what holds with the weakest case included, so "every model" becomes "the four models together" when one model does not move.

> *Before.* The gain is not equal across architectures. ResNet-18 is the exception: it gains only 0.8 points, with an interval that includes zero, so we do not claim a gain for it.
>
> *After.* The gain ranges from 0.8 points on ResNet-18 to 4.1 on ViT-B (Table 2).

Each statistic appears once. Where the table has the interval, the text gives the effect alone. Write a share as a percentage alone, without the count beside it.

A number the author has not verified stays out of the claim. Put a visible placeholder in the draft (`\textcolor{red}{[medical images: being checked]}`) at the end of the paragraph, without the value, and tell the author that the result is reported once it is verified, whichever way it comes out.

This follows the order Why, Trends, Exceptions, Recap. Report differences and ratios when the claim is about a difference. Always say what a number is compared against.

See worked example 2 in `prose.md`.

Failure: walking through the table row by row. If the paragraph would still be true with the table deleted and every number kept, it is a transcript.

When the exception's numbers are not in the table under discussion, give them in the sentence and leave `% TODO(author): pointer to the per-setting table or appendix`.

### E-FINDING — a highlighted finding

Job: give the reviewer the one result per research question worth retelling.

Shape: the box holds one or two sentences in everyday words: what was observed that a reader would not have guessed → what it says about the paper's mechanism. The paragraph below the box holds the numbers: what the reader would expect if the mechanism were wrong → what happened instead.

The headline effect belongs to the main results paragraph (E-MAIN), and the box is for the result beyond it. When the research question has only this one paragraph, the headline is its lead-in. A reader who opens the paper at the box understands every word in it. There is no passage file for this code, so read `E-MECH.md`.

> *Before.* \textbf{Finding 1.} Pruning by agreement improves accuracy by 4.1 points ($p=0.002$), including on classes the filter never modified.
>
> *After.* \textbf{Finding 1.} Removing noise from one class also helps the classes that had none. The classes share features, and the noise had damaged those.

### E-CONTROL — ruling out an alternative explanation

Job: show that the result has the cause you claim.

Shape: the alternative explanation, stated fairly → the control that separates it from yours → what each explanation predicts → what happened.

Authors' notes often give a control and its result without naming what it rules out. State what it rules out when that follows from the design of the control, and list the reading in your handover note for the author to confirm.

> The drop could come from the pruned subset being class-imbalanced and not from label noise. We test this with a class-balanced variant of every scoring rule. If imbalance were the cause, balancing would close the gap. It closes 0.9 of the 6.3 points.

### E-MECH — explaining why

Job: connect the outcome to the mechanism identified earlier.

Shape: the question → the internal quantity you measure and why it is the right one → what it shows → the link back to the diagnosis section. Re-measure the same quantity that the diagnosis used, before and after the method.

### E-EXCEPT — exceptions, failures, calibration

Job: earn trust by showing where the claim stops.

Shape: where the method does worse or the claim weakens → the cause, if known, with evidence → what the reader should conclude about scope. State it neutrally. An unexplained exception is reported as unexplained.

> On the two smallest datasets the method matches random pruning. Both have fewer than 40 examples per class, which leaves the neighbor-disagreement score too few clean neighbors to compare against.

---

## Back matter

### RW — related work

Job: place the paper among the answers to its question.

Shape: one paragraph per research question or assumption, and never per keyword. In each: what that line of work established → what it assumes → how this paper differs in question or assumption. End each paragraph with the relation to this paper in one sentence.

A citation supports a specific statement. "Prior work has studied X [1–7]" supports nothing. Say what those works showed.

### LIMIT — limitations

Job: say what cannot be concluded from the study.

Shape: each limitation as a boundary of the claim (what was not tested, which assumption could fail) with its consequence. Two to four items. No apology, and no limitation that is secretly a boast.

### CONCL — conclusion

Job: leave the reader with the claim, its evidence, and its boundary.

Shape: three to five sentences. The finding, in words different from the abstract → the evidence in one sentence → the boundary or the next question. No new claims.

---

## Connective tissue

### CAP-FIG / CAP-TAB — captions

Job: make the figure or table understandable without the body text.

Shape: sentence one is the takeaway, in bold. It may carry the one headline number with its setting. Then one or two sentences on how to read it: what the axes, colors, or columns mean, and the setting. A caption is as long as the reader needs to read the figure or table without the body text. Setting numbers (task counts, budgets, number of runs, interval widths) belong in the caption. Result values that the reader can see in the figure or table are not listed again, and the body paragraph is not repeated.

> \textbf{Difficulty-based pruning keeps mislabeled examples.} Fraction of mislabeled examples retained at each keep rate, for four scoring rules (colors) on ImageNet with 10\% label noise. The dashed line is random pruning.

### Headings and bold lead-ins

Job: let a reader who only skims headings, lead-ins, and captions reconstruct the argument.

| Where | Form | Example |
|---|---|---|
| Section that diagnoses or analyzes | the concept, or a question | `The Noise Concentration Effect`, `What If the Score Saw Clean Labels?` |
| Subsection in problem setup or method | noun phrase | `Problem Formulation`, `Disagreement Score` |
| Subsection that reports a finding | a full claim | `Pruning Retains Noise at 2.4 Times Its Base Rate` |
| Paragraph in setup | one to three word label | `Datasets.` `Baselines.` `Threat model.` |
| Paragraph that reports a finding | a full claim | `Class balancing does not close the gap.` |

Parallel components get parallel sub-headings in the same order. Stage names in a pipeline figure reappear word for word as the lead-ins of the paragraphs that describe them.

Test: `python3 scripts/skim.py main.tex` prints the skim view. See `review.md`.

### TRANS — bridges and appendix pointers

A section opens by using what the previous section established. A pointer to the appendix states the result and then gives the location.

> The trend holds for all four scoring rules (Appendix~B).

and never "More results are in Appendix B."

### PLAIN — the plain-language sentence

After a dense claim in the abstract, the introduction, or a key result, add one sentence in everyday words. It is the sentence a reviewer will repeat in the discussion.

Write it as a literal, affirmative restatement of the finding. This author avoids metaphors and "X, not Y" frames, so when the only plain version you can find needs one of those, leave the sentence out.

> Put simply, pruning by difficulty keeps the mistakes.
