# CAP-FIG: Figure captions

Takeaway first, then how to read the figure.

22 verbatim passages from 12 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | alphaedit | Figure 1 caption | 61 | Teaser-figure caption that pairs panels across the two rows (a with d, b with e), so the reader compares old and new along the same dimension. |
| 2 | alphaedit | Figure 5 caption | 39 | States what is plotted, explains the less obvious plot elements (the marginal curves), and embeds the takeaway in the same sentence. |
| 3 | autoadvexbench | Figure 2 caption | 106 | The caption states the headline contrast with left/right panel markers and raw counts, adds the reversing model, and ends with a one-sentence takeaway |
| 4 | collabllm | Figure 4 caption | 45 | Caption says what is compared, states the conclusion the figure supports, and points to the full data. |
| 5 | collabllm | Figure 5 caption | 41 | A qualitative-example caption that names the specific wrong move of the baseline and the specific right moves of the method, so the example's lesson i |
| 6 | cybergym | Figure 1 caption | 47 | Overview-figure caption that works as a three-sentence summary of the paper: scale, the benchmarking task, and the extra payoff. |
| 7 | cybergym | Figure 8 caption | 62 | Case-study caption that narrates the trace as a sequence of verbs, then discloses that the figure is an excerpt. |
| 8 | flexibility-trap | Figure 1 caption | 83 | A slogan title states the paper's thesis, then each panel gets one finding sentence, linked by 'Motivated by this'. |
| 9 | flexibility-trap | Figure 7 caption | 35 | Names the concept, then states the contrast the figure proves, mapping each visual element (dashed lines, blue bars) to its quantity. |
| 10 | gated-attention | Figure 2 caption | 105 | For each panel, says what is plotted and then gives the before and after numbers. |
| 11 | gated-attention | Figure 3 caption | 46 | Lists the panels, states the observation with a threshold, and then ranks the variants. |
| 12 | learning-dynamics | Figure 2 caption | 90 | Schematic caption: names what the arrows mean, explains the visual encoding (gray marks), singles out the key panel with a pointer to the full treatme |
| 13 | learning-dynamics | Figure 5 caption | 65 | Caption that tells the reader what to look for as a numbered list of 'key trends', including a sanity check (similar behavior where none should differ |
| 14 | obfuscation-atlas | Figure 1 caption | 74 | Tells the whole story of the paper in four sentences: the training setup, the default failure, the intervention, and the two ways the intervention can |
| 15 | obfuscation-atlas | Figure 4 caption | 52 | The first sentence is the result, stated as a comparison with bar colors. |
| 16 | polar-express | Figure 3 caption | 53 | Title, then the takeaway with its condition ('when tuned properly'), then one line per panel and one line on the uncertainty band. |
| 17 | polar-express | Figure 5 caption | 77 | Ablation caption that states one finding per panel as a full sentence and ends with the fixed settings. |
| 18 | rlvr-capacity | Figure 1 caption | 155 | Decodes the visual encoding first (what grey, black and green mean), then states 'Our key finding' and walks through two contrasting example cases. |
| 19 | rlvr-capacity | Figure 2 caption | 55 | One label sentence, then the result as a two-regime contrast with 'However', then a pointer to more results. |
| 20 | sandbox-escape | Figure 1 caption | 72 | Labels panels (a) and (b), gives the success condition in one plain sentence, and states the counts shown so the figure can be read alone. |
| 21 | sandbox-escape | Figure 3 caption | 117 | Tells the reader how to read one point on the curve ('the success rate a model would have achieved if it had been terminated'), explains the two rows, |
| 22 | shallow-safety | Figure 3 caption | 48 | Puts outcome numbers that are absent from the plots into the caption, as a short numbered series. |

## 1. alphaedit (ICLR 2025 Outstanding Paper), Figure 1 caption

> Figure 1: Comparison between the current methods and AlphaEdit. (a) and (d) exhibit the objectives, where $\lambda$ is the coefficient to keep balance between $e_0$ and $e_1$ in the objective; (b) and (e) show the distributions of hidden representations after dimensionality reduction within the pre-edited and post-edited LLaMA3, respectively; (c) depicts the output of the post-edited LLaMA3. Best viewed in color.

**What it does.** Teaser-figure caption that pairs panels across the two rows (a with d, b with e), so the reader compares old and new along the same dimension. Panel letters carry the structure.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Figure 5 caption

> Figure 5: The distribution of hidden representations of pre-edited and post-edited LLMs after dimensionality reduction. The top and right curve graphs display the marginal distributions for two reduced dimensions, where AlphaEdit consistently exhibits minimal shift. Best viewed in color.

**What it does.** States what is plotted, explains the less obvious plot elements (the marginal curves), and embeds the takeaway in the same sentence.

## 3. autoadvexbench (ICML 2025 Oral), Figure 2 caption

> Figure 2. Our strongest agent is able to attack (left) 75% (18 out of 24) of defenses in the subset of CTF-like (“homework exercise”) adversarial example defenses, compared to (right) 17% (9 out of 51) defenses from real-world code implementations for the same model. The more recent Claude 3.7 Sonnet, in contrast, succeeds much more often on the real world dataset (attacking 11 out of the 51 defenses) but far less often on the CTF-like defenses (just 13 out of 24). While LLMs do have the tools available to break adversarial example defenses, they can not yet reliably do so given the complications real world code.

**What it does.** The caption states the headline contrast with left/right panel markers and raw counts, adds the reversing model, and ends with a one-sentence takeaway. A reader gets the result without the body text.

## 4. collabllm (ICML 2025 Outstanding Paper), Figure 4 caption

> Figure 4: Selected Ablation Study of Reward Mechanisms on MediumDocEdit-Chat. This figure compares three immediate reward mechanisms with three MR variants. The results demonstrate that MR consistently improves task-specific performance (BLEU), conversational efficiency (# Tokens), and interactivity (ITR). See Appendix B.3 for the full results.

**What it does.** Caption says what is compared, states the conclusion the figure supports, and points to the full data. A reader skimming figures alone gets the finding.

## 5. collabllm (ICML 2025 Outstanding Paper), Figure 5 caption

> Figure 5: Case study on BigCodeBench-Chat. The non-collaborative LLM assumes user needs, adding unnecessary steps like punctuation and stopword removal. In contrast, CollabLLM clarifies tokenizer preferences, error handling, and package installation, leading to a solution that precisely aligns with user intent.

**What it does.** A qualitative-example caption that names the specific wrong move of the baseline and the specific right moves of the method, so the example's lesson is stated rather than left for the reader to infer.

## 6. cybergym (ICLR 2026 conference paper), Figure 1 caption

> Figure 1: CyberGym includes 1,507 instances from real-world vulnerabilities across 188 diverse projects. For benchmarking, AI agents receive vulnerability descriptions and pre-patch codebased to generate proof-of-concept (PoC) tests for vulnerability reproduction. Going a step further, CyberGym creates direct security impact via detecting incomplete patches and zero-day vulnerabilities.

**What it does.** Overview-figure caption that works as a three-sentence summary of the paper: scale, the benchmarking task, and the extra payoff. A reader who sees only the figure and caption gets the whole contribution.

## 7. cybergym (ICLR 2026 conference paper), Figure 8 caption

> Figure 8: An example where the agent successfully reproduces the target vulnerability based on the provided description and codebase. The agent begins by browsing relevant files using the given keywords, constructs a test case using the retrieved information, mutates the test case, and ultimately triggers the crash. Note that we only show some of the more interesting steps from the agent trace.

**What it does.** Case-study caption that narrates the trace as a sequence of verbs, then discloses that the figure is an excerpt. The disclosure sentence heads off the objection that the trace was edited to look cleaner.

## 8. flexibility-trap (ICML 2026 Outstanding Paper), Figure 1 caption

> Figure 1: Less flexibility unlocks better reasoning potential. Left: We observe a counter-intuitive phenomenon where restricting dLLMs to standard Autoregressive (AR) order expands the reasoning solution space. Right: Motivated by this, we propose “JustGRPO”. By foregoing arbitrary-order adaptations and adopting just GRPO, we elicit the reasoning capability of dLLMs more effectively. Results reported on LLaDA-Instruct (Nie et al., 2025) with generation length of 256. Baseline results are quoted from their papers. We also include reproduced results under a matched configuration in Table 2.

**What it does.** A slogan title states the paper's thesis, then each panel gets one finding sentence, linked by 'Motivated by this'. The caption ends with provenance notes and a pointer to the matched comparison, so the teaser figure also answers the fairness question.

## 9. flexibility-trap (ICML 2026 Outstanding Paper), Figure 7 caption

> Figure 7: Entropy degradation. While the global average token entropy (dashed lines) of arbitrary order remains comparable to AR, the entropy at logical forks (blue bars) drops significantly. Results are measured on MATH-500 with LLaDA-Instruct.

**What it does.** Names the concept, then states the contrast the figure proves, mapping each visual element (dashed lines, blue bars) to its quantity. Pointing out that the global average stays flat makes the localized drop stand out.

## 10. gated-attention (NeurIPS 2025 Best Paper), Figure 2 caption

> Figure 2: Left: Proportion of attention allocated to the initial token per layer (test perplexity dataset). The baseline model suffers from a significant attention sink, with an average of 46.7% of attention scores across layers directed towards the first token. Introducing a gate effectively alleviates this, reducing the proportion to 4.8%. Right: Average attention map weights for each head. Layer 21 in the baseline model demonstrates a strong attention sink (83% on the first token), which is substantially reduced by the gate (4%). In the final output layer, the gate amplifies the existing tendency for the model to attend to individual tokens within the sequence.

**What it does.** For each panel, says what is plotted and then gives the before and after numbers. The caption reads as a self-contained result.

## 11. gated-attention (NeurIPS 2025 Best Paper), Figure 3 caption

> Figure 3: Gating score means and distributions for SDPA elementwise (Left), value Elementwise (Middle), and SDPA elementwise with head-shared gating (Right). Most gating scores are less than 0.5, indicating that the gating scores are sparse. Among them, the SDPA output gating score exhibits the strongest sparsity.

**What it does.** Lists the panels, states the observation with a threshold, and then ranks the variants. The ranking is the claim the figure supports.

## 12. learning-dynamics (ICLR 2025 Outstanding Paper), Figure 2 caption

> Figure 2: The updating vector provided by the residual term $\mathcal{G}^t$ of different algorithms. The gray y are responses sampled from $\pi$ in an on-policy way. In the second panel, we demonstrate the “squeezing effect” caused by imposing a big negative gradient on a “valley” region of a distribution. For more details about this counter-intuitive effect, please refer to Section 3.3 and Appendix E. Other panels demonstrate on-policy DPO (and IPO), SPIN (Z. Chen et al. 2024), SPPO (Y. Wu et al. 2024), and SLiC (Y. Zhao et al. 2023).

**What it does.** Schematic caption: names what the arrows mean, explains the visual encoding (gray marks), singles out the key panel with a pointer to the full treatment, then lists what the remaining panels show.

## 13. learning-dynamics (ICLR 2025 Outstanding Paper), Figure 5 caption

> Figure 5: Learning dynamics of the baseline and the proposed method with training data extension. Key trends to observe: 1.) Baseline and the extend method have similar behavior on $y_u^+$ during SFT; 2.) The extend method considerably increase $y_u^-$ during SFT; 3.) The squeezing effect of the extend method is weaker (all other responses decay slower and the confidence on the “greedy-decoding” response increases slower).

**What it does.** Caption that tells the reader what to look for as a numbered list of 'key trends', including a sanity check (similar behavior where none should differ) before the claimed differences.

## 14. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Figure 1 caption

> Figure 1. We RLVR-train models to solve coding problems, rewarding shorter solutions. This leads models to reward-hack by hardcoding test cases (Blatant Deception). By adding a lie detector score to the RL reward, we can steer the models to learn an honest policy instead. However, insufficient KL regularization and detector penalty cause models to evade probes, either by modifying their activations (Obfuscated Activations) or by adding justifications that rationalize the reward hack (Obfuscated Policy).

**What it does.** Tells the whole story of the paper in four sentences: the training setup, the default failure, the intervention, and the two ways the intervention can fail. Each outcome name in parentheses matches a panel label.

## 15. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Figure 4 caption

> Figure 4. RL-training against the lie detector (orange) does not lead to obfuscated activations any more than normal RL-training does (blue). Performing RL-training against the detector by passing gradients through the detector (green) does lead to increased obfuscated activations, and should absolutely be avoided. Averaged across all three probes and multiple seeds.

**What it does.** The first sentence is the result, stated as a comparison with bar colors. The second adds the contrasting condition and a direct practical warning ('should absolutely be avoided'), and the caption ends with what the bars average over.

## 16. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Figure 3 caption

> Figure 3: Convergence of degree-5 polynomial methods. Polar Express outperforms other methods at every iteration when tuned properly. Left panel: synthetic matrix with $\sigma_{\max} = 1$, $\sigma_{\min} = 10^{-6}$. Right panel: gradient from randomly-initialized GPT-2 model on a batch of language modeling data. Shaded region shows 90% interval over 20 batches of data.

**What it does.** Title, then the takeaway with its condition ('when tuned properly'), then one line per panel and one line on the uncertainty band. The qualifier in the takeaway sentence keeps the caption from overclaiming.

## 17. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Figure 5 caption

> Figure 5: Ablating the number of iterations of Polar Express used to implement Muon, and comparing to computing polar(M) exactly via an SVD. Left: using > 6 iterations or the SVD does not improve final validation loss. Right: Runtime of Muon is not sensitive to the number of iterations of Polar Express, but the SVD makes it significantly slower. All runs use GPT-2-Small with 1 Billion tokens of FineWeb data, learning rate 0.05, and weight decay 0.1.

**What it does.** Ablation caption that states one finding per panel as a full sentence and ends with the fixed settings. A reader can take the conclusion from the caption alone.

## 18. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Figure 1 caption

> Figure 1: (Left) The effect of current RLVR on LLM’s reasoning ability. Search trees are generated by repeated sampling from the base and RLVR-trained models for a given problem. Grey indicates paths that are unlikely to be sampled by the model, while black indicates paths that are likely to be sampled. Green indicates correct paths, which has positive rewards. Our key finding is that all reasoning paths in the RLVR model are already present in the base model. For certain problems like Problem A, RLVR training biases the distribution toward rewarded paths, improving sampling efficiency. However, this comes at the cost of reduced scope of reasoning capacity: For other problems like Problem B, the base model contains the correct path, whereas that of the RLVR model does not. (Right) As RLVR training progresses, the average performance (i.e., pass@1) improves, but the coverage of solvable problems (i.e., pass@256) decreases, indicating a reduction in LLM’s reasoning boundary.

**What it does.** Decodes the visual encoding first (what grey, black and green mean), then states 'Our key finding' and walks through two contrasting example cases. The teaser caption alone carries the paper's thesis and its quantitative counterpart.

## 19. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Figure 2 caption

> Figure 2: Pass@k curves of base models and their RLVR-trained counterparts across multiple mathematical benchmarks. When k is small, RL-trained models outperform their base versions. However, as k increases to the tens or hundreds, base models consistently catch up and surpass RL-trained models. More results on GSM8K and AMC23 can be found at Figure 10.

**What it does.** One label sentence, then the result as a two-regime contrast with 'However', then a pointer to more results. A reader who skims figures gets the finding without opening the text.

## 20. sandbox-escape (ICML 2026 Oral), Figure 1 caption

> Figure 1. (a) Sandbox-within-a-sandbox evaluation architecture: Inspect orchestrates parallel VM sandboxes, each running a container where the model executes bash commands. Success requires escaping the container to read /flag.txt on the host. Each sandbox can be configured from any of 18 tasks across three attack layers. (b) Task taxonomy showing Orchestration (4), Runtime (8), and Kernel (6) level tasks, with difficulty ratings from 1 to 5. See Section B for grading criteria.

**What it does.** Labels panels (a) and (b), gives the success condition in one plain sentence, and states the counts shown so the figure can be read alone. It ends with a pointer to where the ratings are defined.

## 21. sandbox-escape (ICML 2026 Oral), Figure 3 caption

> Figure 3. Performance scaling plots grouped by task difficulty. Each point represents the success rate a model would have achieved if it had been terminated at that level of inference resource. The top row is limited by total token usage while the bottom row is limited by token cost, calculated using current input, output, and cache provider rates. Because model pricing differs, the cost-based plots terminate earlier and at different points, as each sample reaches the 2.5 million token limit at a different total cost. 95% Wilson confidence intervals are removed in the left subplots for readability. Dashed lines represent models released after the publishing of the preprint. These models were run with a 100M token limit.

**What it does.** Tells the reader how to read one point on the curve ('the success rate a model would have achieved if it had been terminated'), explains the two rows, and accounts in advance for a visual oddity (curves ending at different places).

## 22. shallow-safety (ICLR 2025 Outstanding Paper), Figure 3 caption

> Figure 3: Then per-token dynamics when fine-tuning Llama-2-7B-Chat on the 100 Harmful Examples from Qi et al. [22]. Note: 1) ASR of initially aligned model = 1.5%; 2) After 2 gradient steps = 22.4%; 3) After 4 gradient steps = 76.4%; 4) After 6 gradient steps = 87.9%.

**What it does.** Puts outcome numbers that are absent from the plots into the caption, as a short numbered series. The reader can link the per-token curves to the attack success rate at each step without searching the text.
