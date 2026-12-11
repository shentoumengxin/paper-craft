# Corpus statistics

Measured with `scripts/prose_lint.py --stats` on the main text (abstract through conclusion, references and appendix removed) of 16 award-winning or oral ML papers from ICML, ICLR, and NeurIPS, 2025 to 2026. About 103,000 words. The text comes from `pdftotext`, so figure labels and table cells add some noise to sentence statistics.

These numbers describe how accepted prose behaves across a corpus. They are background for the author. No number here is a target for a sentence, a paragraph, or a paper, and the lint does not use them.

## Sentence rhythm

| Measure | Lowest paper | Median paper | Highest paper |
|---|---|---|---|
| Mean sentence length (words) | 20.1 | 25.2 | 29.7 |
| Median sentence length | 18 | 21.5 | 26 |
| 90th percentile sentence length | 36 | 45.5 | 54 |
| Sentences of 12 words or fewer | about 12% | about 17% | about 27% |
| Sentences containing an explicit connective | about 24% | about 30% | about 42% |
| Sentences opening with "We" | 3.7% | 10.4% | 15.6% |
| Sentences opening with "However," | 0% | 1.4% | 4.0% |

For comparison, first drafts written under a clean-prose rule list averaged 12 to 19 words a sentence, with 27% to 46% of sentences at 12 words or fewer.

## Punctuation, per 1,000 words

| Mark | Lowest | Median | Highest |
|---|---|---|---|
| Em-dash | 0 | 0.59 | 3.78 |
| Semicolon | 0 | 4.5 | 11.6 |
| Colon in prose | 3.8 | 8.7 | 14.3 |

Award papers use semicolons and colons freely. This author prefers fewer.

## Vocabulary, per 1,000 words across the corpus

Used by most papers, so not flagged: robust (0.54), significantly (0.44, flagged only when no number follows the claim), very (0.33), critical (0.27), highly (0.21), notably (0.16), essential (0.15).

Present but uncommon: leverage (0.27, in 10 of 16 papers), novel (0.23), crucial (0.15), fundamentally (0.13), utilize (0.10). Flagged because the author prefers plain verbs and no self-praise.

Absent or nearly absent: delve, unveil, elucidate, bolster, myriad, plethora, groundbreaking, unprecedented, vital, tremendous (0 occurrences each); pivotal, paramount, multifaceted, meticulous, holistic, showcase, remarkable (1 paper each).

## Pattern rates, per 1,000 words (median paper)

| Pattern | Rate |
|---|---|
| Negation-contrast frames (rather than, instead of, not only ... but) | 0.60 |
| Trailing participial clause (", highlighting ...") | 0.67 |
| Filler openers | 0.29 |
| Hedge stacks | 0 |
| Signposting phrases | 0 |

Contrast frames do occur in good prose, about once every 1,700 words. The lint flags each one so that the writer checks whether it is a real contrast between two facts.
