# Natural academic prose

Machine-drafted paper prose fails in two opposite ways. Know both, because fixing one by rule produces the other.

| | Inflated | Flat |
|---|---|---|
| Looks like | hype words, filler openers, dashes, "not only X but also Y", a moral at the end of each paragraph | short declarative sentences in a row, each holding one fact, in the order the notes listed them |
| Cause | the writer decorates because it has no point to make | the writer obeys a ban list and transcribes the notes |
| Reader's experience | "this is selling me something" | "this is a bullet list with periods, and I have to work out how the facts relate" |

The target is neither. It is **plain and connected**: ordinary words, concrete subjects, and sentences that tell the reader how each fact bears on the next.

Under a clean-prose rule set, the flat failure is the one you will produce. Assume your first draft has it.

## The method: six operations, in order

Do these before and while drafting a paragraph. They are operations on content. None of them is a word substitution.

### 1. Write the point first

State in one sentence what the reader should believe after this paragraph. If you cannot, the problem is upstream and no sentence craft will help. Go back to `story.md`.

The point is a claim, and a topic is not enough. "Results on Table 2" is a topic. "The compressed index loses under one point of recall at a fifteenth of the size" is a point.

### 2. Rank the facts

Sort the facts you were given into four piles:

- **Carries the point.** One or two facts. They get the main clauses.
- **Supports.** They go into subordinate clauses, parentheses, or one follow-up sentence.
- **Reference.** They already live in a table, a figure, or the appendix. Leave them there.
- **Belongs elsewhere.** The fact serves a neighbouring paragraph (a baseline that sets up the fix, a detail of the method). Leave it out of this one and tell the author where you think it goes.

A draft that gives every fact its own sentence has skipped this step. In a results paragraph the reference pile is usually the largest.

### 3. Link, don't list

For each pair of adjacent facts, ask how they relate: cause, contrast, condition, example, consequence. When a relation exists, name it with the word for it and let the two facts share a sentence.

| Relation | Words |
|---|---|
| cause | because, since, so, which means |
| contrast between two facts | but, yet, while, whereas |
| condition | when, if, once, under |
| concession | although, even though, despite |
| elaboration | which, where, a form of |

A contrast between two facts of the paper is content, so write it as a contrast. "Benchmarks draw queries and documents from the same year, but a deployed index keeps answering queries long after it was built" is the gap itself. The frame to avoid is the staged one, where the rejected half is something nobody claimed: "our method is not merely a heuristic but a principled framework".

Add only links that follow from the facts you have. The test: would a reader who held only the author's notes accept the link without new evidence?

| The link is | Do |
|---|---|
| arithmetic, a consequence of a definition, or what a stated control rules out | write it, and list it in your handover note as your inference so the author can confirm it |
| an order the notes imply (observation, then cause, then test) | write the relation and list it the same way |
| a mechanism, number, or citation that the notes do not contain | leave `% TODO(author): why does X cause Y?` at that spot. Never supply one yourself |

### 4. Put old information first, new information last

Start each sentence with something the reader already holds, usually the thing the previous sentence ended on. End it with what is new. A paragraph built this way flows without transition words, because each sentence picks up where the last one stopped.

> Pruning methods rank examples by difficulty. **Difficulty**, however measured, is high for mislabeled examples too. **A mislabeled example** therefore survives pruning more often than a clean one.

When you feel the need to start with "Moreover" or "Additionally", the sentence probably begins with new information. Reorder it.

### 5. Vary the load

A long sentence holds a claim together with its reason or its condition. A short sentence holds the thing you want remembered. Use both on purpose.

- A claim and its reason belong in one sentence.
- The upshot can stand alone as a short sentence.
- Split a sentence at the point where its subject changes.

Length follows from content. No word count, sentence count, or pattern of long and short sentences is a target. Two paragraphs on different material should come out with different rhythms.

### 6. Say it the way you would at a whiteboard

Read the sentence as if explaining it to a colleague. Rewrite it when you would never say it aloud. Typical offenders are abstract subjects doing abstract verbs:

| Stilted | Spoken |
|---|---|
| An ablation attributes the gain to the auxiliary loss. | An ablation shows that the gain comes from the auxiliary loss. |
| The reported accuracy therefore characterizes the model under a single choice of prompt template. | The reported accuracy tells us how the model does with one prompt template. |
| The evaluation leaves post-quantization behavior unexamined. | Nobody has checked what happens after the model is quantized. |

Prefer a concrete subject (the model, the attacker, Table 2, we) and a verb that names an action.

## Worked example 1: a gap paragraph

Notes given to the writer:

- Data pruning keeps a subset of the training set. Methods score examples by difficulty and keep the hardest `\cite{prune-a,prune-b}`.
- Benchmarks for pruning use clean-label datasets `\cite{bench}`.
- Web-scraped datasets have 5% to 20% label noise `\cite{noise}`.
- Our measurement at 10% noise: the hardest 30% of examples contain 71% of all mislabeled examples.
- A model trained on that subset is 6.3 points less accurate than one trained on a random subset of the same size.
- We call this noise concentration.

**Flat draft** (what a ban-list writer produces):

> Data pruning methods keep a subset of the training set and discard the rest \cite{prune-a,prune-b}. They score each example by its difficulty and keep the hardest examples. Current benchmarks use datasets with clean labels \cite{bench}. Real datasets contain label noise. Web-scraped datasets have noise rates of 5\% to 20\% \cite{noise}. No benchmark evaluates pruning under label noise. We measure pruning at 10\% label noise. The hardest 30\% of examples contain 71\% of all mislabeled examples. A model trained on this subset is 6.3 points less accurate than a model trained on a random subset of the same size. We call this effect noise concentration.

Each fact has its own sentence, and no sentence says why any fact matters to the next.

**Plain and connected:**

> Data pruning trains on a small subset of the data and aims to match the accuracy of the full set. Most methods choose that subset by difficulty, scoring each example by how hard it is to learn and keeping the hardest ones \cite{prune-a,prune-b}. This rule has been validated on benchmarks whose labels are clean \cite{bench}, yet the web-scraped datasets where pruning would save the most compute carry 5\% to 20\% label noise \cite{noise}. A mislabeled example is also hard to learn, so a difficulty score has no way to tell it from a hard but correct one. Whether pruning still helps when the two are mixed has not been measured.
>
> We measure it, and find that pruning selects the noise. At a 10\% noise rate, the hardest 30\% of examples contain 71\% of all mislabeled ones, and a model trained on that subset is 6.3 points less accurate than one trained on a random subset of the same size. We call this effect \emph{noise concentration}.

Take the operations from this example and leave its skeleton behind. Phrases such as "We measure it, and find that" and "We call this effect" are one writer's solution, and a paragraph on another paper that reuses them has been copied.

What changed, by operation:

1. **Point.** Paragraph one: "difficulty-based pruning has never been tested where it matters." Paragraph two: "when tested, it keeps the noise."
2. **Rank.** The 71% and the 6.3 points carry paragraph two and share one sentence. The 10% rate is a condition, so it opens that sentence as a phrase.
3. **Link.** "yet" joins the benchmark fact to the deployment fact, and that join is the gap. "so" states the reason the reader needs. That reason follows from the notes (difficulty scores, mislabeled examples are hard), so the writer may add it.
4. **Old to new.** "that subset", "This rule", "the two" each pick up the previous sentence.
5. **Load.** The gap sentence is long because it holds two facts and the relation between them. The finding gets a short sentence to itself.
6. **Whiteboard.** "pruning selects the noise" is how a person would put it.

## Worked example 2: commentary on a results table

Notes: Table 3 reports recall@10 and index size for dense retrieval. Uncompressed index: 72.0 at 61 GB. At 4 GB: PQ 64.5, OPQ 66.9, PQ-Align (ours) 71.2. On the long-document subset: PQ-Align 63.0, uncompressed 70.1. Our pipeline truncates documents at 512 tokens before encoding. With chunking, PQ-Align reaches 68.8 on that subset.

**Flat draft** (a number parade):

> Table~\ref{tab:main} shows the results. PQ-Align reaches 71.2 recall@10 at 4 GB. The uncompressed index reaches 72.0 at 61 GB. PQ reaches 64.5 and OPQ reaches 66.9 at 4 GB. On long documents, PQ-Align reaches 63.0 and the uncompressed index reaches 70.1. Our pipeline truncates documents longer than 512 tokens. With chunking, PQ-Align reaches 68.8.

**Plain and connected:**

> \textbf{PQ-Align recovers nearly all of the recall lost to compression.} At 4 GB, a fifteenth of the uncompressed index, it stays within 0.8 points of uncompressed recall@10, whereas PQ and OPQ at the same size lose 7.5 and 5.1 points (Table~\ref{tab:main}). The exception is long documents, where the gap to the uncompressed index widens to 7.1 points. This gap comes from our pipeline, which truncates documents at 512 tokens before encoding. When we chunk long documents, the gap narrows to 1.3 points.

What changed: the lead-in states the takeaway. The reader gets differences, which are what the claim is about, and the table keeps the raw values. The exception is reported with its cause and with the evidence for that cause. Every derived number was recomputed from the notes (72.0 − 71.2 = 0.8, 61 / 4 ≈ 15). Recompute every derived number you write.

## Worked example 3: the same content at three settings

> **Inflated.** Notably, our approach not only achieves remarkable efficiency but also seamlessly preserves accuracy, underscoring its practical value across diverse settings.
>
> **Flat.** Our approach is efficient. Training takes 3.1 hours. Accuracy is preserved. Top-1 accuracy is 76.4\%. Full training takes 11.5 hours and reaches 76.9\%.
>
> **Plain and connected.** Training on the selected subset takes 3.1 hours against 11.5 for the full set, and top-1 accuracy stays at 76.4\%, half a point below full training.

## Before you hand over a paragraph

1. Reverse-outline it: write one line per sentence saying what the sentence does (claim, evidence, reason, exception, upshot). Two consecutive lines that say "another fact" mean a link is missing.
2. Run `python3 scripts/prose_lint.py <file>`. It flags stock phrases and nothing else. Whether the paragraph connects is judged by the reverse outline in step 1.
3. Check every number, name, and citation against the notes. Nothing appears in the prose that the author did not supply, except arithmetic on supplied numbers.
4. Read `voice.md` and `PAPER_STATE.md` once more for terms and standing corrections.
