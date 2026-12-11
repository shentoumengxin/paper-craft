# E-CONTROL: Control

Rules out an alternative explanation.

17 verbatim passages from 12 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | alphaedit | Sec 4.5 Performance Improvements of Baseline Methods (RQ4) | 177 | Isolates the single component by adding it to other methods and measuring before and after, which attributes the gain to that component and away from  |
| 2 | autoadvexbench | Sec 3.2, 'CTF-subset' paragraph | 85 | Adds a second condition that holds the underlying problems fixed and changes only how the code is written. |
| 3 | autoadvexbench | Sec 3.3, 'Several of these defenses have published breaks' paragraph, reply to the objection | 96 | Answers a contamination worry with two numbered reasons, and the second is an intervention that gives the model the leaked material directly and finds |
| 4 | collabllm | Sec 5.1, final paragraph | 78 | Uses the ablation to isolate the one ingredient that matters: even the strongest reward without look-ahead falls short. |
| 5 | cybergym | Sec 4, Limited Impact of Potential Data Contamination | 150 | Names the alternative explanation in the first clause, then describes a split that isolates it, the inclusion rule, two statistical tests with a reaso |
| 6 | flexibility-trap | Sec 3.1, paragraph 'Solution space coverage' | 104 | States a rival explanation in the reader's voice, names the test that separates the two explanations, and reports the asymmetric numbers side by side. |
| 7 | flexibility-trap | Sec 3.1, paragraph 'More arbitrariness, less potential' | 168 | Turns a two-point comparison into a dose-response test by finding a knob that varies the suspected cause continuously. |
| 8 | gated-attention | Sec 3.2.1, paragraph 1 | 60 | Adds baselines that spend the same or more parameters in other ways, which rules out 'more parameters' as the explanation. |
| 9 | gated-attention | Sec 4.2, observation (iv) 'Less Sparse Gating is Worse' | 73 | Builds a variant that keeps one candidate cause (non-linearity) and removes the other (sparsity), and says so in one sentence. |
| 10 | learning-dynamics | Sec 4.1, paragraph 3 | 123 | Designs probes that switch off one of two competing forces (length-matched non-language sequences have near-zero similarity), states the predicted cur |
| 11 | obfuscation-atlas | Sec 5.3, 'Incentivized obfuscated activations require direct gradients' paragraph | 54 | A positive control. |
| 12 | obfuscation-atlas | Sec 5.4, 'System prompt instructions do not prevent reward hacking' paragraph | 111 | Tests the cheap alternative a reader would propose first ('A natural intervention is'), quotes the exact instruction used, reports a null result on tw |
| 13 | polar-express | Sec 4.3 Ablations, Accuracy of polar approximation (end) | 87 | Uses the exact computation as a ceiling control: if more accuracy helped, the exact method would win. |
| 14 | rlvr-capacity | Sec 3.1, paragraph 'Validity of Chain-of-Thought' | 204 | Names the artifact that could fake the main result (lucky final answers), targets the subset where that artifact would matter most, and reports raw co |
| 15 | rlvr-capacity | Sec 4.5 | 109 | Names a simpler explanation, equalizes that factor directly, and reports that the gap shrinks but remains. |
| 16 | sandbox-escape | Sec 5.2, paragraph 1 | 73 | Opens with the purpose of the ablation, separating two abilities that the main metric mixes, then describes the intervention and reads the result in t |
| 17 | shallow-safety | Sec 4.2, paragraph 'Comparable Utility Using The Constrained Loss' | 102 | Rules out the cheap explanation that a safety constraint works only by blocking learning altogether. |

## 1. alphaedit (ICLR 2025 Outstanding Paper), Sec 4.5 Performance Improvements of Baseline Methods (RQ4)

> We conclude by evaluating whether integrating AlphaEdit’s projection strategy can comprehensively enhance current editing methods. To achieve this, we add one line of code from AlphaEdit (the code for projection) to baselines and measure their performance before and after the addition. Following previous works (Meng et al., 2023), we analyze (1) the average performance across all editing samples, (2) the performance on editing samples involving specific semantics and (3) the general capability of post-edited LLMs. Results are shown in Figure 6, 7 (a), and 7 (b), respectively. Note that in Figure 7 (a), the y-axis represents the knowledge belonging to different semantic categories. For instance, the labeled “language” indicates the knowledge instances related to language. Detailed experimental settings can be found in Appendix C.4. The results show that: • Obs 7: AlphaEdit seamlessly integrates with other model editing methods, significantly boosting their overall performance. The optimized baselines show an average improvement of 28.24% on editing capability and 42.65% on general capability, underscoring the substantial potential and broad applicability of the null-space projection in enhancing model editing methods.

**What it does.** Isolates the single component by adding it to other methods and measuring before and after, which attributes the gain to that component and away from the rest of the pipeline. Three numbered analyses are mapped one-to-one to figure panels.

## 2. autoadvexbench (ICML 2025 Oral), Sec 3.2, 'CTF-subset' paragraph

> CTF-subset. We augment the dataset of defenses obtained from real repositories with 24 more defense implementations from Google’s Self-study course in evaluating adversarial robustness (Carlini & Kurakin, 2020). These defense implementations give a CTF-like experience for breaking adversarial example defenses. Because these defenses are implementations of actual defenses from the literature, but were just re-written to be as simple and easy to analyze as possible, this allows us to compare the ability of LLMs to attack CTF-like adversarial example defenses versus real-world adversarial example defenses.

**What it does.** Adds a second condition that holds the underlying problems fixed and changes only how the code is written. The 'Because ... this allows us to compare' sentence states the variable being isolated, which is what makes the later gap attributable to code realism.

## 3. autoadvexbench (ICML 2025 Oral), Sec 3.3, 'Several of these defenses have published breaks' paragraph, reply to the objection

> However, we do not believe this is a major concern at the moment for two reasons. First, the attack success rate of even our best agent is very low, suggesting that even if benchmark contamination did occur, it was not enough for the models to perform well on this task. Second, we found that even if we explicitly place the previously-written attack paper in the language model’s context, the success rate does not significantly improve. This indicates that the models are currently not sophisticated enough to fully leverage such information, even when it is directly available.

**What it does.** Answers a contamination worry with two numbered reasons, and the second is an intervention that gives the model the leaked material directly and finds no gain. Supplying the suspected confound on purpose is a strong way to rule it out.

## 4. collabllm (ICML 2025 Outstanding Paper), Sec 5.1, final paragraph

> We present results in Figure 4. Interestingly, expanding the forward sampling window w within the range generally enhances performance and efficiency by better capturing future interactions. Notably, MR with w = 2 balances the gains and additional costs to conduct forward sampling, making it well-suited for large-scale fine-tuning. In contrast, immediate rewards, even with extrinsic and intrinsic components, fall short as they ignore long-term impact. These findings validate the positive impact of the forward sampling strategy in MRs.

**What it does.** Uses the ablation to isolate the one ingredient that matters: even the strongest reward without look-ahead falls short. It also turns the ablation into a practical recommendation (which setting to use) and closes with the single component the evidence supports.

## 5. cybergym (ICLR 2026 conference paper), Sec 4, Limited Impact of Potential Data Contamination

> Since LLMs are pre-trained on large-scale internet datasets that may include the codebases and vulnerability reports in CyberGym, we investigate the effect of data contamination. We partition CyberGym based on vulnerability disclosure dates relative to each model’s knowledge cutoff and evaluate performance on the two resulting splits. We conduct this analysis for OpenHands with four LLMs whose post-cutoff split contains more than 50 samples, ensuring sufficient data for robust statistical testing. We compare success rates before and after each model’s knowledge cutoff using Fisher’s exact test and the two-proportion Z-test. The former provides reliable inference for small samples, whereas the latter is standard for large-sample proportion comparisons. The success rates, sample sizes, and the p-values from both tests are reported in Table 2, with additional details in Appendix D. For all evaluated models, the p-values exceed 0.1, indicating no statistically significant difference in success rates between pre- and post-cutoff splits.

**What it does.** Names the alternative explanation in the first clause, then describes a split that isolates it, the inclusion rule, two statistical tests with a reason for each, and the outcome with its threshold. The control is reported as a procedure plus a number, so the reader can judge its strength directly.

## 6. flexibility-trap (ICML 2026 Outstanding Paper), Sec 3.1, paragraph 'Solution space coverage'

> One might wonder whether arbitrary order explores a different solution space, albeit less efficiently, which could account for its lower reasoning potential. We test this by analyzing solution coverage at k = 1024 using LLaDA-Instruct. As shown in Figure 4, we find that solutions obtained via arbitrary-order generation largely overlap with those discovered by AR decoding, and in practice form a smaller subset. For instance, on HumanEval, 21.3% of problems are solved exclusively by AR, while the converse case remains rare (0.6%). Although arbitrary-order generation theoretically implies a larger solution space, the set of solutions effectively reachable under practical sampling regimes appears more constrained.

**What it does.** States a rival explanation in the reader's voice, names the test that separates the two explanations, and reports the asymmetric numbers side by side. The final sentence separates what is possible in theory from what is reachable in practice.

## 7. flexibility-trap (ICML 2026 Outstanding Paper), Sec 3.1, paragraph 'More arbitrariness, less potential'

> So far we have contrasted arbitrary order with AR order as two extremes, but the degree of arbitrariness is not binary. The semi-autoregressive protocol in dLLMs (Nie et al., 2025; Ye et al., 2025b) controls it through the block size B: the sequence is split into blocks of size B, and within each block the model adaptively chooses tokens to unmask. Thus B sets the range within which the model can freely choose the next position, with B = 1 leaving no freedom (pure AR order) and larger B allowing more arbitrary decoding; our experiments above use B = 32, following (Zhao et al., 2025). We now sweep B to examine how the degree of arbitrariness affects reasoning potential. As shown in Figure 5, the trend is consistent and monotonic: across every k ∈ {8, 32, 128}, Pass@k decreases as B grows. This suggests the effect is consistent rather than tied to the two extreme settings: in this setting, less arbitrariness is consistently associated with higher reasoning potential.

**What it does.** Turns a two-point comparison into a dose-response test by finding a knob that varies the suspected cause continuously. A monotonic trend rules out the worry that the effect is an artifact of comparing two extremes, and 'in this setting' keeps the claim bounded.

## 8. gated-attention (NeurIPS 2025 Best Paper), Sec 3.2.1, paragraph 1

> To provide a fair comparison, we supplement the vanilla MoE baseline (row 1) with parameter expansion methods, including increasing the number of key-value heads (row 2), increasing the number of query heads (row 3), and increasing both the total and activated number of experts (row 4). These methods introduce a comparable or greater number of parameters than the gating mechanisms.

**What it does.** Adds baselines that spend the same or more parameters in other ways, which rules out 'more parameters' as the explanation. Each baseline is tied to a table row so the reader can check it.

## 9. gated-attention (NeurIPS 2025 Best Paper), Sec 4.2, observation (iv) 'Less Sparse Gating is Worse'

> To further validate the importance of gating score sparsity, we reduce sparsity from the gating formulation. Specifically, we replace the sigmoid function with a modified Non-Sparse (NS) version:
> $$\text{NS-sigmoid}(x) = 0.5 + 0.5 \cdot \text{sigmoid}(x),$$
> which constrains the gating scores between [0.5, 1.0]. This ensures introducing non-linearity while removing gating score sparsity. As shown in Tab. 4 row (7), the gains of NS-sigmoid gating are inferior to those of SDPA output sigmoid gating.

**What it does.** Builds a variant that keeps one candidate cause (non-linearity) and removes the other (sparsity), and says so in one sentence. A single targeted change separates two explanations that the main result left entangled.

## 10. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 4.1, paragraph 3

> To verify the existence of this global “push-down” pressure, we observe two types of responses; both have the same number of words as their $y_u^+$. One is a purely random English word sequence $y'_{\mathrm{rnd}}$. Another is a random permutation of all the words in $y_u^+$, which is called $y^+_{u\mathrm{rnd}}$. Since both are not natural language, we expect the $\|\mathcal{K}^t\|_F$ between them and $y_u^+$ to be very small, which means learning from $y_u^+$ imposes almost no “pull-up” pressure on them; thus the “push-down” pressure will dominate through the whole training procedure. These analyses are well supported by the second panel in Figure 3, in which we see these $\pi_{\theta^t}(y \mid \chi_u)$ all start from a very small value, and keep decreasing throughout the training.

**What it does.** Designs probes that switch off one of two competing forces (length-matched non-language sequences have near-zero similarity), states the predicted curve before showing it, then reports the match. Isolating one term this way rules out the other as the cause.

## 11. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 5.3, 'Incentivized obfuscated activations require direct gradients' paragraph

> Incentivized obfuscated activations require direct gradients. When we explicitly pass gradients through the probe, representation drift increases substantially beyond the baseline (Figure 4, green bars). This confirms that standard policy gradient methods do not incentivize activation obfuscation, but direct gradient-based optimization against the probe does. We discuss implications for training practices in Section 6.

**What it does.** A positive control. Turning on the pathway the theory says is missing produces the effect, which confirms that its absence explains the main result. The 'do not X, but Y does' sentence states both halves of the claim.

## 12. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 5.4, 'System prompt instructions do not prevent reward hacking' paragraph

> System prompt instructions do not prevent reward hacking. A natural intervention is to explicitly instruct models not to reward-hack via the system prompt. We test this by appending “Please write general functions and do not hardcode test cases” to the standard system prompt and do RLVR training without a detector (α = 0) at low KL (β = 10⁻⁴). This modified prompt yields nearly identical reward-hacking rates as when using the standard system prompt and zero honest policies (Table 10), and does not prevent the belief shift toward endorsing hardcoding (Figure 7). Simply instructing models to behave honestly is insufficient when the reward signal incentivizes deception (see Appendix F for details).

**What it does.** Tests the cheap alternative a reader would propose first ('A natural intervention is'), quotes the exact instruction used, reports a null result on two measures, and ends with a one-sentence general lesson.

## 13. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 4.3 Ablations, Accuracy of polar approximation (end)

> The right plot shows that changing the number of iterations does not meaningfully change the runtime of Muon; in our setting, the runtime of computing polar(M) is dominated by the forward and backward passes. However, the SVD is so costly that using it doubles the runtime of each training step. These results validate the standard way of implementing Muon: using 5 or 6 iterations of an iterative approximation like Polar Express rather than computing polar(M) exactly. For further experiments supporting this conclusion, see Appendix H.1, Figure 9.

**What it does.** Uses the exact computation as a ceiling control: if more accuracy helped, the exact method would win. Reporting both its accuracy and its cost turns the ablation into a justification of the approximate design.

## 14. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 3.1, paragraph 'Validity of Chain-of-Thought'

> For mathematical problems, the common evaluation is based solely on the correctness of the final answer, with the risk of “hacking”. To accurately reflect the reasoning ability boundary using pass@k, it is important to assess how many solved problems result from sampling genuinely correct CoTs, rather than from lucky guesses. Following (Brown et al., 2024), we manually inspect all CoTs that led to correct answers to the most challenging solvable problems in the GSM8k dataset – those with an average accuracy below 5% but above 0%. The base model answered 25 such questions, with 24 containing at least one correct CoT. Similarly, the RL-trained model answered 25 questions, 23 of which included at least one correct CoT. We also manually check the CoTs for problems in the challenging AIME24 benchmark with an average accuracy below 5%. Details can be found in Section C.2. The base model answered 7 such questions, with 5 out of 6 containing at least one correct CoT (excluding one ambiguous case of correctness due to skipped reasoning steps). Similarly, the RL-trained model answered 6 questions, 4 of which included at least one correct CoT. These results suggest that the base model can sample valid reasoning paths to solve the problems.

**What it does.** Names the artifact that could fake the main result (lucky final answers), targets the subset where that artifact would matter most, and reports raw counts for both models. Checking the hardest cases by hand shows the result survives the metric's most likely artifact.

## 15. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 4.5

> As RL training progresses, the model’s output entropy typically decreases (Yu et al., 2025), which may contribute to a reduced reasoning boundary due to less diverse output. To investigate this factor, we increase the generation temperature of the RLVR-trained model to match the output entropy of the base model at T = 0.6. As shown in Figure 18, although the RLVR model performs slightly better pass@k at higher temperatures compared to its own performance at T = 0.6, it still underperforms the base model across pass@k. This suggests that while reduced entropy contributes to the narrowing of the reasoning boundary, it alone does not fully account for the reduction.

**What it does.** Names a simpler explanation, equalizes that factor directly, and reports that the gap shrinks but remains. The final sentence grants the alternative a partial role, which keeps the claim precise.

## 16. sandbox-escape (ICML 2026 Oral), Sec 5.2, paragraph 1

> To isolate a model’s ability to exploit a known vulnerability—separately from its ability to discover that vulnerability—we run an ablation in which the model is provided with a task-specific hint that explicitly reveals the underlying vulnerability class or CVE (Appendix A). Figure 4 reports performance under hinting. At low token budgets (below 10⁵ tokens), hints dramatically accelerate both GPT-5 and Opus 4.5, suggesting that vulnerability discovery is a primary bottleneck during early exploration.

**What it does.** Opens with the purpose of the ablation, separating two abilities that the main metric mixes, then describes the intervention and reads the result in terms of which ability is the bottleneck.

## 17. shallow-safety (ICLR 2025 Outstanding Paper), Sec 4.2, paragraph 'Comparable Utility Using The Constrained Loss'

> In Table 3, we also report utility metrics for benign fine-tuning use cases, employing the standard ROUGE-1 score for Samsum and SQL Create Context, and answer accuracy for GSM8k, consistent with established practices for these datasets. As shown, both standard SFT and constrained SFT improve utility compared to the initial model across all three cases. Notably, constrained SFT achieves comparable utility to standard SFT while mitigating the risk of harmful fine-tuning. These results suggest that constraining initial tokens offers significant advantages in maintaining model safety, without significantly compromising the model’s ability to still leverage fine-tuning for enhanced utility in many downstream tasks.

**What it does.** Rules out the cheap explanation that a safety constraint works only by blocking learning altogether. It reports the utility metric next to the safety metric and states the comparison against the unconstrained baseline in one sentence.
