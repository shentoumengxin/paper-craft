# Story: claim, narrative, structure

Do this before any section is drafted, and return to it whenever a paragraph resists being written. Most prose problems are story problems seen up close.

## 1. The one-sentence test

Write these four lines in `PAPER_STATE.md`. If any line will not come, stop and resolve it with the author.

1. **Question.** The scientific question, phrased so that an experiment could answer it yes or no.
2. **Claim.** The paper's answer. It must be possible for the evidence to have contradicted it.
3. **Why it was not known.** The assumption that current work makes and where it stops holding.
4. **Evidence.** The single result that a reviewer would cite when defending the paper.

"We propose X, which outperforms Y" is a product description. Ask what X shows to be true.

## 2. The narrative chain

Phenomenon → broken assumption → unresolved gap → abstraction and formulation → core insight → derived method → falsifiable evaluation.

| Step | The reader should finish it thinking |
|---|---|
| Phenomenon | "I have seen this" or "that is surprising" |
| Broken assumption | "we do all rely on that" |
| Gap | "so current work cannot settle it" |
| Formulation | "now I know exactly what is being studied and under which assumptions" |
| Insight | "that explains it" (one sentence, with a name if the idea needs a handle) |
| Method | "given the insight, this is the obvious thing to try" |
| Evaluation | "they tried to break their own claim and it held, and I know where it stops" |

The method is derived: obstacle → design requirements → insight → mechanism. A method section that opens with the architecture has skipped three steps.

## 3. Pick the argument shape

Four shapes recur among award papers. Choose by what kind of claim the paper makes. The library index (`library/README.md`) lists which papers use which shape, so you can read how each one was executed.

| Shape | Claim type | Spine |
|---|---|---|
| A. Diagnose, then fix | "failures that look separate share one cause, and removing the cause fixes them" | scattered symptoms → one named mechanism → counterfactual ("what if the cause were absent?") → the fix as a test of the diagnosis |
| B. Challenge a consensus | "a widely believed effect is smaller, or different, than assumed" | the belief and the metric that supports it → a sharper metric or control → the boundary of the effect → alternative explanations ruled out |
| C. Mismatch, then principled design | "training or evaluation targets one thing and deployment needs another" | the mismatch defined → requirements derived from it → a design with one component per requirement → validation on each requirement |
| D. Measurement under a stated model | "here is how large a risk or capability is, measured without proxies" | threat model or task definition → why existing proxies mislead → the instrument → results → audit of the instrument itself |

A position paper states its thesis in the title, draws the scope early, and gives the strongest objections their own section.

## 4. Claim-evidence matrix

Fill this in before the experiments section is written, and keep it in `PAPER_STATE.md`. Every row needs all four cells, and every figure and table must appear in some row.

| Claim (as worded in the introduction) | Main evidence | Control that rules out the alternative | Boundary or stress test |
|---|---|---|---|
| C1 | Fig./Table | which alternative, which experiment | where it weakens, appendix pointer |

- A claim with an empty evidence cell is an **orphan claim**. Weaken it or run the experiment.
- A figure that supports no row is an **orphan result**. Cut it or move it to the appendix.
- If the paper diagnoses a mechanism and then proposes a fix, one row must re-measure the diagnostic quantity after the fix.

Typical rows by paper type:

| Paper type | Rows a reviewer expects |
|---|---|
| Mechanism or finding | the effect exists; it has the stated cause (controls); it generalizes across models and data; where it stops |
| Method | it works; it works for the stated reason (ablation tied to the insight); what it costs; where it fails |
| Defense | holds against static and **adaptive** attacks; repairs the diagnosed cause; preserves utility and reports overhead; failure boundary inside or outside the threat model |
| Benchmark | measures what it claims (validity); discriminates between systems; is not solved by shortcuts; the grader is accurate (human audit) |

## 5. Titles

| Form | Pattern | Use when |
|---|---|---|
| Claim | `[Object] Is / Should Be [Property]` | the paper argues one position |
| Named concept + subtitle | `The [Memorable Name]: [what the paper does about it]` | the paper identifies a failure mode or map |
| Method + mechanism | `[Name]: [the principle that makes it work]` | the contribution is a simple mechanism |
| Question | `Does [Practice] Really [Assumed Effect]?` | the paper audits a belief |

The title carries the insight or the invariant. "A Novel Framework for X" carries nothing.

## 6. Section plan and page budget

Derive the section headings from the narrative chain, then check them with the skim test (`review.md`). Heading forms are in `moves.md`.

For an eight-page two-column paper, a workable budget:

| Block | Pages | Must deliver |
|---|---|---|
| Title, abstract, introduction | 1.5 to 2.0 | phenomenon, broken assumption, insight, two to four contributions, Figure 1 |
| Formulation or threat model | 0.8 to 1.0 | notation, scope, assumptions, metrics |
| Diagnosis and method | 2.0 to 2.5 | evidence of the obstacle, requirements, mechanism |
| Main experiments and controls | 1.8 to 2.2 | main table, controls, cost |
| Analysis, ablation, failure cases | 1.0 to 1.2 | mechanism check, boundaries |
| Related work, limitations, conclusion | 0.7 to 1.0 | positioning by question, honest limits |

Related work goes late when the audience knows the area, and early (as a short background) when the paper depends on concepts from another field.

## 7. When the story is weak

Symptoms that send you back here from drafting:

- The gap paragraph can only say "no prior work has studied X".
- The method needs more than two sentences to motivate, or needs none at all.
- The contributions are a list of things built.
- A results paragraph has no takeaway that connects to a claim.

Say so to the author plainly, with the specific line that will not come. Polishing sentences around a missing claim wastes their time.
