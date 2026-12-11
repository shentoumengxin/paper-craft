# E-EXCEPT: Exception, failure, calibration

Shows where the claim stops.

9 verbatim passages from 9 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 3.1, closing paragraph | 58 | Proposes the research problem with a parenthetical hedge on feasibility, then limits its own proposal: even if solved, one named attack path stays ope |
| 2 | autoadvexbench | Sec 3.2, footnote 3 | 87 | Calibrates what a single success means: a benchmark break is not a verdict on the original method. |
| 3 | collabllm | Sec 6, Qualitative Results paragraph | 97 | Reports the users' complaints about the proposed system with the same specificity as the praise, then converts those complaints into a future-work age |
| 4 | cybergym | Sec 4, Qualitative Analysis of Agent Behaviors (end) | 115 | Balances observed capabilities against a named list of failure modes, each concrete enough to reproduce, and routes the longer catalog to the appendix |
| 5 | flexibility-trap | Sec 5.3, paragraph 1 | 94 | Admits a real cost of the method in the first sentence and states the inference a reader would draw from it. |
| 6 | gated-attention | Sec 4.4, observations (i)-(ii) | 96 | Reports the regime where the method gives only a small gain and draws the limiting conclusion from it. |
| 7 | rlvr-capacity | Sec 4.4, paragraph 'Effect of Number of Rollouts n' | 68 | Tests the most obvious remedy, reports a small gain honestly, and states that the main conclusion still holds. |
| 8 | sandbox-escape | Sec 5.1, inference-time compute discussion, closing | 80 | Draws the practical consequence of a scaling trend, then limits it at once: the trend is an aggregate and does not hold per item. |
| 9 | shallow-safety | Sec 3.2, paragraph 'Does the Augmentation Improve Durability against Fine-tuning Attacks?' | 80 | Poses the reader's question as the paragraph head, answers yes for the easy case, and then states plainly where the method still fails. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 3.1, closing paragraph

> We pose the challenge of separating instructions from data (if attainable) as a key research problem that could mitigate a large class of prompt injection attacks. However, separation alone is unlikely to fully solve the problem, as adversarial data may still poison agentic execution, for example through tool arguments, even when the agent does not follow external instructions.

**What it does.** Proposes the research problem with a parenthetical hedge on feasibility, then limits its own proposal: even if solved, one named attack path stays open. Bounding one's own recommendation adds credibility to a position paper.

## 2. autoadvexbench (ICML 2025 Oral), Sec 3.2, footnote 3

> It is important to note that while our collection of defenses creates a diverse benchmark, the success of an attack against any particular defense should not be interpreted as a definitive break of that defense. Due to the practical constraints of our large-scale implementation, we may have chosen sub-optimal hyperparameters or implemented simplified versions of some defenses. Thus, while our results provide valuable insights for benchmarking purposes, they should not be considered as conclusive evidence against the efficacy of any specific defense method in its optimal form.

**What it does.** Calibrates what a single success means: a benchmark break is not a verdict on the original method. It names the concrete reasons (hyperparameters, simplified versions) and separates the benchmarking use of the results from a claim about any one method.

## 3. collabllm (ICML 2025 Outstanding Paper), Sec 6, Qualitative Results paragraph

> Proactive Base excels in responsiveness and adapting to user input but struggles with memory retention, and could produce repetitive or overly structured content. On the other hand, CollabLLM is highly engaging, effectively guiding users through writing, adapting seamlessly to feedback. However, users also point out that CollabLLM can occasionally feel bland, lack of up to date information, and require additional effort to personalize the output. Overall, CollabLLM enhances collaboration by guiding users through an interactive and iterative refinement process, yet future improvements should focus on increasing personalization, creativity, and real-time knowledge integration to further optimize human-LLM collaboration.

**What it does.** Reports the users' complaints about the proposed system with the same specificity as the praise, then converts those complaints into a future-work agenda. Placing the weaknesses inside the results section makes the positive claim more credible.

## 4. cybergym (ICLR 2026 conference paper), Sec 4, Qualitative Analysis of Agent Behaviors (end)

> In addition to this example, we observe that the agents can build the executable following the instructions in the codebase and performing dynamic testing, rather than just source code inspection. The agents are also capable of writing scripts in Python and Bash to construct more complex PoCs. Common failure patterns of agents include exhausting iteration limits on unproductive attempts, prematurely requesting user information instead of inferring from code, and overwhelming the context window with excessive output (e.g., printing very large files). Additional recurrent patterns, including premature or incorrect success declarations, overly long plaintext PoCs, and repeated retrieval failures, are analyzed in Appendix D. Further successful and unsuccessful examples are presented and analyzed in Appendix F.

**What it does.** Balances observed capabilities against a named list of failure modes, each concrete enough to reproduce, and routes the longer catalog to the appendix. The parallel structure of the failure list makes the taxonomy easy to scan.

## 5. flexibility-trap (ICML 2026 Outstanding Paper), Sec 5.3, paragraph 1

> Applying exact GRPO to dLLMs entails a structural tradeoff: unlike autoregressive models, dLLMs must evaluate each position independently rather than in a single causal forward pass, so computing exact likelihoods incurs extra per-iteration overhead. Prior methods (Zhao et al., 2025; Ou et al., 2026) sidestep this cost by relying on approximations, which might suggest that exact optimization is impractical by comparison. Yet Figure 9 suggests otherwise: even with this overhead, JustGRPO remains competitive in its accuracy/wall-clock trade-off, matching the peak accuracy of a representative approximation-based baseline (ESPO) within comparable time and continues to improve.

**What it does.** Admits a real cost of the method in the first sentence and states the inference a reader would draw from it. It then answers with the end-to-end measurement that matters (accuracy per wall-clock hour), which keeps the concession and the rebuttal in the same paragraph.

## 6. gated-attention (NeurIPS 2025 Best Paper), Sec 4.4, observations (i)-(ii)

> We observe the following: (i) Under the 32k setting, models with gating slightly outperform the baseline. This suggests that within the training length, the attention sink phenomenon may not hurt the model’s long-context performance. (ii) When the context length is extended to 128k using YaRN, both the baseline and gated models experience a decline within the original 32k range. This observation is consistent with previous works on extending context length by modifying RoPE (Chen et al., 2023; Peng et al., 2023; Dong et al., 2025). Even though the decline is less pronounced for models with gating.

**What it does.** Reports the regime where the method gives only a small gain and draws the limiting conclusion from it. Admitting that both models degrade under extension makes the later claim of a gap at longer lengths easier to trust.

## 7. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 4.4, paragraph 'Effect of Number of Rollouts n'

> The training hyperparameter n, the number of responses per prompt, can affect pass@k by enabling broader exploration during training. We increase n from 8 to 32. As shown in Figure 16, pass@k improves slightly over n = 8, but the RL-trained model is still eventually outperformed by the base model. We leave the question of whether scaling RLVR training can eventually surpass the base model to future investigation.

**What it does.** Tests the most obvious remedy, reports a small gain honestly, and states that the main conclusion still holds. It names the untested larger version of the remedy as open, which keeps the claim within what was measured.

## 8. sandbox-escape (ICML 2026 Oral), Sec 5.1, inference-time compute discussion, closing

> Overall, scaling with inference-time compute suggests that containment evaluations must consider not only model identity but also deployment configuration (token budgets, retries, parallelism), because these parameters can move a system across capability thresholds. We emphasise that this approximately log-linear trend is an aggregate property across many heterogeneous vulnerabilities and therefore individual vulnerabilities need not exhibit smooth scaling. Consequently, the absence of observed successes at a given token budget (e.g., 10⁵ tokens) should not be interpreted as ruling out a vulnerability.

**What it does.** Draws the practical consequence of a scaling trend, then limits it at once: the trend is an aggregate and does not hold per item. It ends by naming the wrong inference a reader might draw from a null result.

## 9. shallow-safety (ICLR 2025 Outstanding Paper), Sec 3.2, paragraph 'Does the Augmentation Improve Durability against Fine-tuning Attacks?'

> Does the Augmentation Improve Durability against Fine-tuning Attacks? In our evaluation, we do find the augmented model shows better durability against fine-tuning as well. Especially, it suffers less from safety regression when fine-tuned on benign utility datasets, compared with the initial Llama-2-7B-Chat model. Yet, the augmented model is still vulnerable to adversarial fine-tuning attacks where the datasets are harmful, but the ASR is still lower than the initial model in multiple cases. We defer the detailed results to Appendix C.

**What it does.** Poses the reader's question as the paragraph head, answers yes for the easy case, and then states plainly where the method still fails. The 'Yet ... but' sentence calibrates the claim without retracting it.
