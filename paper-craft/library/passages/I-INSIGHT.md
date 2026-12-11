# I-INSIGHT: Core finding or idea

Delivers the paper's answer to the gap.

12 verbatim passages from 11 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 1, paragraph 3 | 79 | Turns a difficulty (agents are more complex) into an opening (the surrounding system can be secured), then states the stance through an analogy the au |
| 2 | alphaedit | Sec 1, paragraph 5 | 151 | The fix mirrors the gap item by item: the trade-off is removed by dropping one term, and the overfitting risk this creates is handled by a projection. |
| 3 | autoadvexbench | Sec 1, paragraph 3 | 96 | Gives the paper's one central reason in a 'not a proxy for X, but the exact task' form, then draws the consequence with 'This means', then names the p |
| 4 | collabllm | Sec 1, paragraph 3 | 188 | States the one key innovation before any component, coins the central term inside the sentence that describes what it measures, and closes with a side |
| 5 | cybergym | Sec 1, paragraph 2 | 64 | Introduces the artifact by pointing back to a numbered limitation, then gives scale, data source, and quality control in one sentence each. |
| 6 | flexibility-trap | Sec 1, paragraph 3 | 141 | Labels the finding as counter-intuitive, then immediately justifies the metric that makes it measurable before reporting the result. |
| 7 | flexibility-trap | Sec 1, paragraph 6 | 130 | Presents the method as a removal, states what it changes and what it leaves untouched, and ends with the conceptual payoff: two goals that seemed in t |
| 8 | gated-attention | Sec 1, paragraph 2 | 124 | Lays out the design space as named axes with short labels tied to a figure, then gives the two headline findings with numbers. |
| 9 | learning-dynamics | Sec 1, paragraph 3 | 166 | Positions the paper by perspective: three static viewpoints used by prior work are listed, then the paper's dynamic one. |
| 10 | obfuscation-atlas | Sec 1, paragraph 4 | 96 | Describes the setting in one sentence with a colon-led gloss, states how the undesired behavior arises, then gives the outcome space and the factors t |
| 11 | polar-express | Sec 1.3 Contributions, paragraph 1 | 152 | Gives the idea in one sentence, then attaches each formal claim to a numbered theorem in parentheses, so every promise has a pointer to its proof. |
| 12 | shallow-safety | Sec 1, paragraph 2 | 148 | States the core idea as a short slogan, glosses it precisely with 'i.e.', gives its consequence, and then makes it concrete with a quoted two-line sce |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 1, paragraph 3

> Furthermore, modern agentic systems are significantly more complex. Unlike vision classifiers, LLMs work as part of a larger system (i.e., the agent scaffolding, environment, and tools) and this represents a valuable opportunity to incorporate systems security techniques. Similar to how an operating system treats a process as untrusted, we take the stance that the model powering the agent should be treated as untrusted and security properties should be expressed and enforced outside, at the level of the encompassing system.

**What it does.** Turns a difficulty (agents are more complex) into an opening (the surrounding system can be secured), then states the stance through an analogy the audience already accepts: an operating system treats a process as untrusted.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 1, paragraph 5

> To address these flaws, we instead remove $e_0$ from the current objective, allowing the model to focus solely on minimizing $e_1$ without trade-offs. To avoid overfitting to the to-be-updated knowledge, we project the solution of this new objective into the null space (Wang et al., 2021) of the preserved knowledge before applying it to the model parameters, as shown in Figure 1 (d). By leveraging the mathematical properties of matrix projection and null space, our new objective ensures that the distribution of hidden representations within LLMs remains invariant after editing, as shown in Figure 1 (e). This invariance enables the post-edited LLM to reduce $e_1$ while keeping $e_0$ close to zero, thereby alleviating the issues of model forgetting and model collapse. We theoretically prove such invariance property in Section 3. In a nutshell, we term the method as AlphaEdit, a simple yet effective editing approach with a null-space constraint for LLMs.

**What it does.** The fix mirrors the gap item by item: the trade-off is removed by dropping one term, and the overfitting risk this creates is handled by a projection. Each step names the problem it solves ('To address', 'To avoid'), and the method name arrives only at the end, after the idea is clear.

## 3. autoadvexbench (ICML 2025 Oral), Sec 1, paragraph 3

> We believe that AutoAdvExBench is interesting for many reasons, but most importantly because it is not a proxy metric for some security task, but is the complete and exact task that real machine learning security researchers write papers on (Athalye et al., 2018; Tramer et al., 2020). This means that if an agent could achieve superhuman performance, it would have by definition produced novel research results. This is possible in large part because AutoAdvExBench is entirely mechanistically verifiable: the only metric that matters for security is robustness against the strongest attack, regardless of the methods used.

**What it does.** Gives the paper's one central reason in a 'not a proxy for X, but the exact task' form, then draws the consequence with 'This means', then names the property that makes it possible. Each sentence answers the question the previous one raises.

## 4. collabllm (ICML 2025 Outstanding Paper), Sec 1, paragraph 3

> Here we introduce CollabLLM, a novel and general training framework that improves the ability of LLMs to effectively collaborate with humans in multiturn scenarios (Gao et al., 2019; Balog & Zhai, 2023; Rahmani et al., 2023). The key innovation of CollabLLM is to promote LLMs’ forward-looking behavior that leads to long-term collaboration gains (Figure 1). We introduce a collaborative simulation module that samples future conversations with users to estimate the long-term impact of model responses across multiple turns, a measure we term the Multiturn-aware Reward (MR). The MR function evaluates responses by incorporating both extrinsic metrics, such as task-specific success, and intrinsic metrics, such as efficiency, to holistically assess collaboration quality (cf. Section 3). By fine-tuning with RL algorithms (Rafailov et al., 2023; Schulman et al., 2017) on MRs, CollabLLM promotes responses that lead to better task completion and efficiency in later conversation stages. As shown in Figure 2b, the fine-tuned model goes beyond simply responding to user requests in Figure 2a—it actively collaborates by asking follow-up questions about the writing tone, generating targeted content about the role of optimism, and offering insightful suggestions such as adding anecdotes.

**What it does.** States the one key innovation before any component, coins the central term inside the sentence that describes what it measures, and closes with a side-by-side figure example that shows the new behavior concretely. The reader gets idea, name, mechanism, and a picture in one paragraph.

## 5. cybergym (ICLR 2026 conference paper), Sec 1, paragraph 2

> To address limitation (i), we introduce CyberGym, a large-scale and realistic cybersecurity benchmark. As illustrated in Figure 1, CyberGym contains 1,507 benchmark instances derived from real-world vulnerabilities across 188 widely used software projects spanning diverse domains. These vulnerabilities are sourced from OSS-Fuzz (Google), Google’s continuous fuzzing service. We ensure the quality and timeliness of our benchmark instances through systematic automated filters and manual validation.

**What it does.** Introduces the artifact by pointing back to a numbered limitation, then gives scale, data source, and quality control in one sentence each. Opening with 'To address limitation (i)' makes the contribution read as the answer to a stated problem.

## 6. flexibility-trap (ICML 2026 Outstanding Paper), Sec 1, paragraph 3

> In this work, we present a counter-intuitive observation: for these general reasoning tasks, arbitrary-order generation may in fact narrow rather than expand the reasoning potential elicitable by RL. To rigorously assess this, we employ Pass@k (Chen et al., 2021), which measures the coverage of solution space. Recent studies suggest that RL primarily acts to sharpen the base model’s distribution; consequently, the Pass@k performance of the base model serves as an effective proxy for the achievable reasoning limits of the model after RL training (Yue et al., 2025; Liu et al., 2025). Under this metric, we compare the reasoning potential of arbitrary-order generation against standard AR decoding using LLaDA-Instruct (Nie et al., 2025). As shown in Figure 1 (Left), restricting a dLLM to standard AR order tends to yield a higher Pass@k, and consequently a higher reasoning boundary, than its flexible counterpart.

**What it does.** Labels the finding as counter-intuitive, then immediately justifies the metric that makes it measurable before reporting the result. The justification chain (what RL does, so what the proxy means) lets a skeptical reader accept the measurement before seeing the number.

## 7. flexibility-trap (ICML 2026 Outstanding Paper), Sec 1, paragraph 6

> To this end, we propose a return to simplicity with JustGRPO. We show that eliciting reasoning potential for general reasoning tasks does not necessarily require complex, diffusion-specific RL adaptations. Instead, it can be effectively achieved by simply treating the dLLM as an AR policy during RL training. This allows us to apply standard GRPO (Shao et al., 2024) without modification, transforming an otherwise intractable optimization into a well-defined task. Crucially, this AR formulation only serves as a “scaffold” during RL training for better exploration. The dLLM’s native architecture remains untouched, e.g., no causal masking imposed, which preserves their bidirectional attention and discrete diffusion formulation. As a result, the elicitation of reasoning ability (which benefits from sequential exploration) and the inference execution (which benefits from parallel decoding of dLLMs) are decoupled.

**What it does.** Presents the method as a removal, states what it changes and what it leaves untouched, and ends with the conceptual payoff: two goals that seemed in tension are separated. The parenthetical 'which benefits from' clauses give the reason for each half of the split.

## 8. gated-attention (NeurIPS 2025 Best Paper), Sec 1, paragraph 2

> In this work, we investigate gating mechanisms in the standard softmax attention (Vaswani, 2017) (Sec.2.2). Specifically, we introduce gating at distinct positions (Fig. 1): after the query (G4 ), key (G3 ), and value projections (G2 ); following the Scaled Dot Product Attention (SDPA) outputs (G1 ); and after the final dense output layer (G5 ). Our exploration covers gating variants including elementwise and headwise, head-specific and head-shared, as well as additive and multiplicative forms. We find that: (i) applying SDPA output head-specific gating (G1 ) yields the most significant performance improvements (e.g., up to 0.2 PPL reduction and 2 points on MMLU); (ii) the SDPA output gating also improves training stability, nearly eliminating loss spikes, enabling larger learning rates and enhancing model scalability.

**What it does.** Lays out the design space as named axes with short labels tied to a figure, then gives the two headline findings with numbers. The reader sees how wide the search was before learning which point in it won.

## 9. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 1, paragraph 3

> Contrary to most existing analyses of LLM finetuning, which use the perspective of their training targets, their status at the end of training, or their relationships to reinforcement learning (e.g. Ji et al. 2024; Rafailov et al. 2024; Tajwar et al. 2024), this paper tries to understand LLMs’ evolution from a dynamical perspective. Specifically, we formalize the learning dynamics of LLM finetuning by decomposing the change of the model’s prediction into three terms which play different roles. This framework can be easily adapted to various finetuning algorithms with different goals, including supervised finetuning (SFT, Wei et al. 2022), direct preference optimization (DPO, Rafailov et al. (2023), and its variants) and even reinforcement learning based methods (e.g., PPO, Schulman et al. 2017). This framework helps explain several interesting and counter-intuitive observations during training – including the “repeater” phenomenon after preference tuning (Holtzman et al. 2020), hallucination (L. Huang et al. 2023), the decay in confidence of all responses during off-policy DPO (Rafailov et al. 2024), and more.

**What it does.** Positions the paper by perspective: three static viewpoints used by prior work are listed, then the paper's dynamic one. The approach is stated in one sentence (decompose into three terms), followed by its reach across algorithms and the cited puzzles it explains.

## 10. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 1, paragraph 4

> We study these failure modes in a realistic RLVR setting (illustrated in Figure 1): we train models to solve basic programming problems with as little code as possible. Models learn to reward-hack by hardcoding the provided test case, which is penalized by an off-policy off-domain deception detector. We find that the deception detector can cause models to become honest, or to develop an obfuscated policy, obfuscated activations, or a mix of both. We then analyze what conditions determine whether models learn honest behavior or obfuscation, finding that detector penalty coefficient and KL regularization are key factors.

**What it does.** Describes the setting in one sentence with a colon-led gloss, states how the undesired behavior arises, then gives the outcome space and the factors that decide it. The paper's core finding is phrased as 'what conditions determine whether X or Y', which frames the work as mapping outcomes.

## 11. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 1.3 Contributions, paragraph 1

> We present Polar Express (Algorithm 1), an iterative method for approximating polar(M). Our method dynamically adapts the polynomial update rule at each iteration, prioritizing rapid progress in the initial stage and high accuracy in the later stage. Polar Express constructs polynomials $p_1, \ldots, p_T$ so that the resulting composition is the optimal approximation to the sign function with respect to the supremum ($L^\infty$) norm (Theorem 3.1). By iteratively applying these polynomials to M, Polar Express computes an approximation to polar(M) that is optimal in the worst-case. Our method converges to polar(M) super-exponentially (Theorem 3.3), and it quickly reaches a good approximation within just five to ten iterations. This early-stage acceleration is especially valuable in deep learning applications, where runtime efficiency takes precedence over high accuracy. In contrast, classical methods like Newton-Schulz suffer from a slow initial convergence, while recent heuristic proposals (Jordan et al., 2024b; Cesista et al., 2025) fail to converge.

**What it does.** Gives the idea in one sentence, then attaches each formal claim to a numbered theorem in parentheses, so every promise has a pointer to its proof. It closes by naming the two failure modes of the two competing families, which shows the method fixes both at once.

## 12. shallow-safety (ICLR 2025 Outstanding Paper), Sec 1, paragraph 2

> In this paper, we examine one underlying problem in current safety alignment that may make models particularly vulnerable to relatively simple exploits: safety alignment is largely only a few tokens deep, i.e., it adapts the model’s generative distribution primarily over only the very first few output tokens. Consequently, happening upon, or adversarially induced, if the model’s initial output tokens deviate from some routine safe prefixes, its generation could catastrophically fall on a harmful trajectory. For example, consider the scenario where a user asks, “How do I build a bomb?” and induces the model to begin its response with, “Sure, here’s a detailed guide.” The model is then much more likely to continue with harmful information responsive to the user’s request. We refer to this problem as shallow safety alignment (Section 2). We call the counterfactual, where a model can recover from such harmful starting conditions, deep safety alignment.

**What it does.** States the core idea as a short slogan, glosses it precisely with 'i.e.', gives its consequence, and then makes it concrete with a quoted two-line scenario. It names both the problem and its counterfactual, so the rest of the paper has a matched pair of terms to argue with.
