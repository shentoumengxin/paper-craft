# Brief: extract verbatim exemplar passages from award-winning ML papers

## Goal

We are building an exemplar library for a paper-writing skill. A writing agent will read 2 to 3 real passages that perform the same rhetorical move it is about to write, drawn from different papers, and calibrate its register to them. Your job is to pull those passages out of the papers assigned to you, verbatim, and label what each one does.

The library must teach transferable craft. A note such as "introduces shallow safety alignment" is useless to someone writing about a different topic. A note such as "states the gap as one measured contrast between what benchmarks test and what deployment does, with both numbers in the same sentence" transfers.

## Input

Plain-text conversions of the PDFs are in `<TEXT_DIR>/`. They come from `pdftotext`, so lines are hard-wrapped, words are hyphenated at line ends, small-caps titles appear as `C OLLAB LLM`, and figure text is interleaved with body text. The files are long. Find the line number of the reference list (`grep -n -i "^references"`) and read the main body up to there in chunks. Skip the appendix except for its top-level headings.

## Output

One JSON file per paper at `<RAW_DIR>/<ID>.json`, where `<ID>` is the short id given in your assignment. Write it with a small Python script or the Write tool, then confirm it loads with `python3 -c "import json,sys; json.load(open(sys.argv[1]))" <file>`.

Schema:

```json
{
  "id": "<ID>",
  "title": "full paper title",
  "venue": "e.g. ICLR 2025 Outstanding Paper",
  "archetype": "one line: what kind of paper this is (mechanism finding / method / benchmark / theory / position / ...) and its argument shape",
  "claim": "the paper's central claim in one plain sentence",
  "skeleton": ["1 Introduction", "2 The ... Issue", "2.1 ...", "  ¶ Bold lead-in.", "..."],
  "style_notes": [
    {"observation": "an observable habit of this paper's prose", "example": "one verbatim sentence showing it"}
  ],
  "passages": [
    {
      "move": "I-GAP",
      "where": "Sec 1, paragraph 2",
      "text": "verbatim passage",
      "does": "one or two sentences on the function of the passage and the craft choice that makes it work, phrased so it transfers to a paper on any topic"
    }
  ]
}
```

`skeleton`: every section and subsection heading of the main body in order, with bold paragraph lead-ins listed under their section as `  ¶ Lead-in text.`. Add appendix top-level headings at the end, prefixed `App `.

`style_notes`: 3 to 5 items. Things a reader can verify, for example how paragraphs open, how the authors hedge, how they use first person, how they refer to figures, sentence length rhythm.

## Move codes

Take a passage for a move only when the paper does that move well. 14 to 22 passages per paper. Prefer passages of 40 to 180 words. The abstract is taken whole.

| Code | Move |
|---|---|
| ABS | the full abstract |
| I-OPEN | Introduction opening: establishes the territory or the phenomenon |
| I-GAP | states the gap, the broken assumption, or the open question |
| I-INSIGHT | "in this paper we ..." : the core idea, finding, or approach |
| I-CONTRIB | contribution list or findings summary |
| SCOPE | says what the paper covers and what it leaves out |
| DEF | introduces and names a concept or term |
| SETUP | problem formulation, notation, or threat model |
| M-MOTIV | motivates a design from an obstacle: why this component must exist |
| M-EQ | equation sandwich: the sentence leading into an equation, the equation, and the sentence interpreting it |
| M-REMARK | a remark that answers an objection before the reader raises it |
| E-SETUP | compact experimental setup: models, data, baselines, metrics |
| E-MAIN | commentary on the main result table or figure |
| E-CONTROL | a control or ablation that rules out an alternative explanation |
| E-MECH | analysis that explains why the result happens |
| E-EXCEPT | an exception, failure case, or honest calibration of a claim |
| RW | related-work paragraph that positions the paper |
| LIMIT | limitations |
| CONCL | conclusion |
| CAP-FIG | a figure caption (take 2 to 3 per paper) |
| CAP-TAB | a table caption (take 1 to 2 per paper) |
| TRANS | a bridge: section opening or closing sentence, or a pointer to the appendix that states the result (take 2 to 4 short ones) |
| PLAIN | a plain-language sentence that restates a dense point simply |

## Verbatim rule

The `text` field is the authors' words exactly. You may only: join hard-wrapped lines, rejoin words hyphenated at a line break, restore small caps or ligature damage, drop footnote markers, and drop figure text that pdftotext interleaved into the paragraph. Keep citations as they appear. For equations, write the equation in LaTeX as best you can read it and keep the surrounding sentences verbatim. Never paraphrase, shorten with "...", or repair the authors' wording. A script will check every passage against the source text, and passages that do not match will be discarded.

## Report

Reply with: the files written, the passage count per paper, and any move you could not find a good example of.
