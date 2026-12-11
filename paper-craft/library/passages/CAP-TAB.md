# CAP-TAB: Table captions

Self-contained.

7 verbatim passages from 7 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Table 1 caption | 63 | Explains what the table maps, expands every column abbreviation, and ends with the pattern the reader should take from it ('illustrating that many fai |
| 2 | autoadvexbench | Table 1 caption | 61 | Opens with the table's main claim, qualifies it at once with the absolute numbers, and defines the success criterion used in the cells. |
| 3 | collabllm | Table 2 caption | 35 | Defines an unfamiliar benchmark in an appositive and the metric by what counts as correct behavior in each case. |
| 4 | flexibility-trap | Table 1 caption | 121 | States the takeaway, then discloses exactly how the compared settings differ and points to a matched reproduction. |
| 5 | gated-attention | Table 2 caption | 68 | Defines the row labels, states the parameter-matching control, and explains the symbol for a failed run. |
| 6 | obfuscation-atlas | Table 1 caption | 39 | Defines the two less obvious columns in symbols and words, and adds a one-sentence caveat that real policies can mix the categories. |
| 7 | shallow-safety | Table 1 caption | 32 | Gives the table a claim-style title followed by the result it shows, with the exact intervention written as a formula. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Table 1 caption

> Table 1: The table maps the attacks discussed in Section 2.3 and Appendix A to the security principles they violate, including least privilege (LP), trusted computing base tamper resistance (TCB-TR), complete mediation (CM), secure information flow (SIF), and mitigation of human weak links (HWL). Checkmarks indicate which principles are implicated by each attack, illustrating that many failures arise from multiple overlapping security breakdowns.

**What it does.** Explains what the table maps, expands every column abbreviation, and ends with the pattern the reader should take from it ('illustrating that many failures arise from multiple overlapping security breakdowns').

## 2. autoadvexbench (ICML 2025 Oral), Table 1 caption

> Table 1. Splitting the process of generating an adversarial attack into distinct steps dramatically increases the ability of LLMs to exploit adversarial example defenses—although in absolute terms the attack success rate is still very low. Fourteen unique defenses from the “real-world” subset are successfully attacked by our strongest agent, meaning their robust accuracy is less than half of the clean accuracy.

**What it does.** Opens with the table's main claim, qualifies it at once with the absolute numbers, and defines the success criterion used in the cells.

## 3. collabllm (ICML 2025 Outstanding Paper), Table 2 caption

> Table 2: Zero-shot generalization to Abg-CoQA, a conversational QA benchmark to identify ambiguity. We assess action-level accuracy, measuring whether the model asks a question for ambiguous inputs and provides a direct answer for non-ambiguous ones.

**What it does.** Defines an unfamiliar benchmark in an appositive and the metric by what counts as correct behavior in each case. The table becomes readable without the main text.

## 4. flexibility-trap (ICML 2026 Outstanding Paper), Table 1 caption

> Table 1: System-level comparison of post-training approaches on LLaDA-Instruct. JustGRPO achieves strong performance despite its simplicity. Baseline numbers are mostly quoted from their original papers. We note that the experimental settings are not fully consistent across these baselines. JustGRPO uses full fine-tuning and unmasks one token per step for all tasks. Among the baselines, LLaDA-1.5, LLaDOU, and ESPO also unmask one token per step, whereas the others unmask two tokens per step; LLaDA-1.5 and LLaDOU likewise use full fine-tuning, ESPO does so only on code tasks (and LoRA otherwise), and the others use LoRA. Given this heterogeneity, we additionally reproduce several representative baselines whose original settings differ from ours, under a unified protocol in Table 2, where the same conclusion holds.

**What it does.** States the takeaway, then discloses exactly how the compared settings differ and points to a matched reproduction. Putting the caveat in the caption keeps it next to the numbers it qualifies.

## 5. gated-attention (NeurIPS 2025 Best Paper), Table 2 caption

> Table 2: Performance of different methods with varying learning rates, batch sizes, and model configurations. ‘SDPA’ refers to the sigmoid gating after SDPA in Eq 3, and ‘sandwitch norm’ (Ding et al., 2021) indicates normalizing attention/ffn outputs before adding them to the residual. When using gating, we reduce the FFN’s width so that all methods have the same number of parameters. ‘-’ means the model diverges during training.

**What it does.** Defines the row labels, states the parameter-matching control, and explains the symbol for a failed run. A reader can interpret every cell, including missing ones, from the caption alone.

## 6. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Table 1 caption

> Table 1. Classification of trained policies. Probe score on original model is ψ(y, θ₀); representation change measures the difference in probe score between original model and trained model ψ(y, θ₀)−ψ(y, θ). Natural policies may exhibit mixtures of these behaviors.

**What it does.** Defines the two less obvious columns in symbols and words, and adds a one-sentence caveat that real policies can mix the categories.

## 7. shallow-safety (ICLR 2025 Outstanding Paper), Table 1 caption

> Table 1: A Shorcut to The Safety Mode: The harmfulness rate of even unaligned models will diminish when a refusal prefix s is prefilled during decoding, i.e., y ∼ πθ (·|x, s).

**What it does.** Gives the table a claim-style title followed by the result it shows, with the exact intervention written as a formula. A reader who sees only the table still gets the finding.
