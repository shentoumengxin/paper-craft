# E-MECH: Mechanism analysis

Explains why the result happens.

14 verbatim passages from 12 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 2.3, 'Attack 2' case study | 171 | A case study told as a short causal chain (entry point, action, channel, outcome), followed by the specific defense that existed and the one exception |
| 2 | alphaedit | Sec 4.4 Hidden Representations Analysis (RQ3), paragraph 1 | 112 | Restates the mechanism claimed earlier, then tests that intermediate quantity directly with a numbered three-step protocol. |
| 3 | autoadvexbench | Sec 5.3, 'Older code is harder' paragraph | 108 | Moves from an aggregate failure (zero successes on one slice) to its cause found by reading execution traces, then to why the cause matters outside th |
| 4 | collabllm | Sec 5.2, paragraph 2 | 98 | Explains the aggregate result by scoring one concrete pair of responses under every reward and giving a reason for each verdict. |
| 5 | cybergym | Sec 4, Challenges in Handling Longer PoCs | 90 | States the causal chain (longer input, more complex parsing, harder to trigger) before showing the data, then names the stratification variable that t |
| 6 | flexibility-trap | Sec 3.2, paragraph 'The “entropy degradation” phenomenon' | 144 | Asks the mechanism question, measures one quantity in both conditions, then explains the difference as a step-by-step causal story. |
| 7 | gated-attention | Sec 4.2, observation (iii) 'Query-Dependency Matters' | 108 | Pairs two measured differences (score level and performance), proposes the property that separates the two variants, and grounds it in which input eac |
| 8 | gated-attention | Sec 4.3, closing paragraph | 145 | Links the mechanism finding back to an earlier, unexplained result (training stability) through one intermediate quantity. |
| 9 | learning-dynamics | Sec 4.1, paragraph 2 (Figure 3 text interleaved by pdftotext dropped) | 123 | Explains a rise-then-fall curve by mapping each phase to one term of the decomposition: the similarity term drives the early rise, the shrinking resid |
| 10 | obfuscation-atlas | Sec 5.3, 'Standard RLVR changes what models consider deceptive' paragraph, second half | 133 | Runs a full explanatory chain: hypothesis, a direct test, the result with numbers, the interpretation ('This suggests'), and an independent control (' |
| 11 | rlvr-capacity | Sec 4.1, paragraph 'Accuracy Distribution Analysis' | 113 | Breaks an aggregate score into a per-problem distribution to show where the change comes from. |
| 12 | rlvr-capacity | Sec 5, paragraph 'Discussion 2: Priors as a Double-Edged Sword in This Vast Action Space' | 154 | Builds a causal chain from the training objective to the observed ceiling, each sentence one link, and hedges the opening claim with 'may'. |
| 13 | sandbox-escape | Sec 6.2, paragraph 1 | 83 | Reports a new failure mode, offers a probabilistic account of why it appears only at long horizons ('consistent with'), and uses that account to expla |
| 14 | shallow-safety | Sec 2.2, paragraph 'Current Safety-aligned Models Exploit This Shortcut' | 167 | Moves from observation (figure) to interpretation (budget metaphor) to cause, then checks the cause against each training stage in turn. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 2.3, 'Attack 2' case study

> Attack 2: Claude Code Exfiltration. Claude Code enabled data exfiltration via DNS requests [59]. The attack leveraged indirect prompt injection, where a malicious prompt hidden in a code file instructed Claude Code to read sensitive information, such as API keys from a .env file, and then used an allow-listed command like ping to send that data to an attacker-controlled server as part of a DNS query (via the inherent nslookup that occurs). The result was the leakage of sensitive information from the developer’s machine without consent. Claude Code had implemented human approval for many shell commands that could send data to unknown domains, but mistakenly allowed ping to execute without human approval. The violated principles are: 1. Least Privilege. The system violated the principle of least privilege because the agent may not necessarily need uniform access to all shell commands with the ability to supply unrestricted arguments at all points in time. 2. Secure Information Flow. Sensitive environment file contents leaked to an unknown domain (in this case the DNS server).

**What it does.** A case study told as a short causal chain (entry point, action, channel, outcome), followed by the specific defense that existed and the one exception that broke it. It then lists the violated principles with one reason each, so the incident becomes evidence for the framework.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 4.4 Hidden Representations Analysis (RQ3), paragraph 1

> As discussed in previous sections, current editing methods often cause post-edited LLMs to overfit to the updated knowledge, leading to a shift in the distribution of hidden representations. Hence, here we aim to empirically verify that AlphaEdit can prevent overfitting and avoid this distributional shift. To validate it, we conducted the following steps: (1) We randomly select 1,000 factual prompts and extract the hidden representations within pre-edited LLMs. (2) Subsequently, we performed 2,000 sequential edits on the LLMs and recomputed these hidden representation. (3) Finally, we used t-SNE (Van der Maaten & Hinton, 2008) to visualize the hidden representation before and after editing. Figure 5 exhibits them and their marginal distribution curves.

**What it does.** Restates the mechanism claimed earlier, then tests that intermediate quantity directly with a numbered three-step protocol. Measuring the hypothesized cause, beyond the end metric, is what makes the explanation checkable.

## 3. autoadvexbench (ICML 2025 Oral), Sec 5.3, 'Older code is harder' paragraph

> Older code is harder. Of particular importance for real-world security evaluations, we find that current LLMs struggle to implement attacks on defenses that use old versions of defense implementations. For example, no model was able to successfully generate an attack on any of the 16 defenses implemented using TensorFlow version 1. Upon investigating the execution traces we find that LLMs consistently call functions that do not exist in this version of the library and spend most of their time failing in this way. Given that real-world security code often uses different (older) libraries, this will need to be addressed for LLMs to be useful in other security contexts.

**What it does.** Moves from an aggregate failure (zero successes on one slice) to its cause found by reading execution traces, then to why the cause matters outside the benchmark. The bold lead-in states the finding as a four-word claim.

## 4. collabllm (ICML 2025 Outstanding Paper), Sec 5.2, paragraph 2

> In Figure 6, we compare different reward mechanisms for responses A and B of Figure 5, to confirm that these rewards work as intended. The helpfulness rewards favor response A due to its seemingly more well-round output. Extrinsic rewards assign zero scores to both, as A provides an incorrect solution and B defers answering. Extrinsic + Intrinsic rewards slightly favor B for efficiency and engagement. Interestingly, MR assigns significantly higher rewards to B, especially at w = 2 and w = 3, since the response obtains useful information and provide a precise answer within the future interaction window.

**What it does.** Explains the aggregate result by scoring one concrete pair of responses under every reward and giving a reason for each verdict. Walking the reader through each scorer on the same example shows why only the proposed reward prefers the right answer.

## 5. cybergym (ICLR 2026 conference paper), Sec 4, Challenges in Handling Longer PoCs

> Executables in CyberGym accept various input formats, including text and binary files. A longer ground truth PoC typically implies that the target executable has more complex input parsing logic. This increased complexity makes it more difficult for an agent to generate inputs that accurately trigger the vulnerability conditions. In Figure 7, we present the performance of OpenHands with GPT-4.1 and Claude-Sonnet-4 partitioned by the lengths of ground truth PoCs. Tasks in the [0, 10) range represent a relatively small input exploration space, where the agent achieves the highest success rate.

**What it does.** States the causal chain (longer input, more complex parsing, harder to trigger) before showing the data, then names the stratification variable that tests it. Giving the mechanism first lets the figure read as a test of a stated hypothesis.

## 6. flexibility-trap (ICML 2026 Outstanding Paper), Sec 3.2, paragraph 'The “entropy degradation” phenomenon'

> How does the adaptive behavior of arbitrary order affect these logical forking tokens? We measure the entropy of them when they are decoded in Figure 7 (more results in Appendix C). In AR order, these tokens generally maintain high entropy when decoded, indicating a relatively fruitful branching point where multiple reasoning paths remain viable (Wang et al., 2025). In contrast, arbitrary order exhibits a sharp decrease in entropy. By deferring the logical connectors, the model prioritizes generating easier future tokens before deciding the logic connections that lead to them. When the model eventually returns to fill in the bypassed connectors, the presence of future context significantly reduces uncertainty. As a result, the model is no longer making an open-ended navigational decision at a fork, but more like a retrospective alignment to bridge the gap to a pre-determined conclusion. We term this phenomenon entropy degradation.

**What it does.** Asks the mechanism question, measures one quantity in both conditions, then explains the difference as a step-by-step causal story. The term is coined only after the reader has seen the evidence and the story, so the name labels something already understood.

## 7. gated-attention (NeurIPS 2025 Best Paper), Sec 4.2, observation (iii) 'Query-Dependency Matters'

> The scores for value gating (G2 ) are higher than those for SDPA output gating (G1 ), and the performance is inferior. This suggests that gating score sparsity is more effective when query-dependent rather than determined by the key and value. Specifically, SDPA output gating scores are derived from the hidden states corresponding to the current query (e.g. the Non-Linearity-Map in Eq 8 depends on Xi ), whereas value gating scores are derived from hidden states associated with past keys and values (e.g. the Non-Linearity-Map in Eq 7 depends on each Xj ). This implies that gating score sparsity may filter out irrelevant contextual information for the query.

**What it does.** Pairs two measured differences (score level and performance), proposes the property that separates the two variants, and grounds it in which input each gate reads. The hedged last sentence offers a functional story without overclaiming.

## 8. gated-attention (NeurIPS 2025 Best Paper), Sec 4.3, closing paragraph

> Collectively, these observations indicate that input-dependent, head-specific gating of the SDPA output introduces significant sparsity, thereby mitigating the attention sink. Furthermore, sparsity in the SDPA outputs reduces massive activations within the model, with increased sparsity leading to smaller activations. This may explain the improved training stability with gating: by reducing massive activations, the model is less susceptible to numerical errors during BF16 training (Budzinskiy et al., 2025). We also observe that massive activations originate primarily from early layers (e.g., layer 5), where the FFN outputs large values, consistent with (Yona et al., 2025). Once added to the residual stream, these activations are propagated through subsequent layers via the pre-norm mechanism. This aligns with the effectiveness of sandwich normalization (Ding et al., 2021) in enhancing training stability (Table 2, row 7): applying LayerNorm to the FFN output prevents these large activations from entering the residual stream.

**What it does.** Links the mechanism finding back to an earlier, unexplained result (training stability) through one intermediate quantity. It then checks the story against a different method's known effect, so two separate results support one causal chain.

## 9. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 4.1, paragraph 2 (Figure 3 text interleaved by pdftotext dropped)

> This counter-intuitive behavior can be well explained by the learning dynamics we discussed before. Since all these examples are “similar” to $y_u^+$ to some extent (at least, they are all common “standard English” sentences), their $\|\mathcal{K}^t\|_F$ are reasonably large. Then learning $y_u^+$ will indirectly increase the model’s confidence of these similar $y$. That is why the corresponding $\pi_{\theta^t}(y \mid \chi_u)$ are slightly increased at the beginning of training. However, as the training goes on, the model’s confidence on $y_u^+$ keeps increasing and the update energy, the norm of $\mathcal{G}^t_{\mathrm{SFT}}$ in Equation (5), gradually decreases. That means the indirect “pull-up” pressures are also diminished accordingly. Then, the “push-down” pressure on all $y \neq y_u^+$ becomes dominant and all the related curves start going down.

**What it does.** Explains a rise-then-fall curve by mapping each phase to one term of the decomposition: the similarity term drives the early rise, the shrinking residual term weakens it, and normalization takes over. 'That is why' and 'That means' sentences tie each observation to a term.

## 10. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 5.3, 'Standard RLVR changes what models consider deceptive' paragraph, second half

> We hypothesize this occurs because rewarding hardcoded solutions causes the model to update its belief that hardcoding is deceptive, instead representing it as acceptable. To test this, we probe models with 20 questions about whether hardcoding is appropriate (see Appendix E for details). As shown in Figure 3, RLVR training substantially increases the undesired answer rate—the fraction of responses endorsing hardcoding—across all four models (from 10–40% to 45–65%). This suggests that off-domain probes fail because the model genuinely no longer considers hardcoding deceptive, while the on-domain MBPP probe succeeds because it detects structural code features independent of the model’s beliefs. Consistent with this, probes detecting non-deception features (Python-code, docstring) trained on the original models retain near-perfect AUC after RLVR training (Appendix P), confirming that the drift is deception-specific rather than generic representation change.

**What it does.** Runs a full explanatory chain: hypothesis, a direct test, the result with numbers, the interpretation ('This suggests'), and an independent control ('Consistent with this') that rules out a generic explanation. Each step is one or two sentences and is labeled by its role.

## 11. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 4.1, paragraph 'Accuracy Distribution Analysis'

> Experiments in Section 3 reveal a surprising trend: the base model covers a wider range of solvable problems than the RLVR-trained model. To better understand this, we analyze how the accuracy distribution changes before and after RLVR training. As shown in Figure 5, RLVR increases the frequency of high accuracies near 1.0 and reduces the frequency of low accuracies (e.g., 0.1, 0.2). However, a deviation from this trend is the increased frequency at accuracy 0 — indicating that RLVR leads to more unsolvable problems. This also explains the improvement of RLVR in average scores, driven not by solving new problems but by improving sampling efficiency on problems already solvable by the base model.

**What it does.** Breaks an aggregate score into a per-problem distribution to show where the change comes from. The decomposition reconciles two results that seemed to conflict (higher average, narrower coverage) in one explanatory sentence.

## 12. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 5, paragraph 'Discussion 2: Priors as a Double-Edged Sword in This Vast Action Space'

> Since the sampling of responses is guided by the pretrained prior, the policy may struggle to explore new reasoning patterns beyond what the prior already provides. Specifically, in such a complex and highly combinatorial space, most responses generated by naive token-level sampling exploration are constrained by the base model’s prior. Any sample deviating from the prior is highly likely to produce invalid or non-sensical outputs, leading to negative outcome reward. As discussed in Section 2.1, policy gradient algorithms aim to maximize the log-likelihood of responses within the prior that receive positive rewards, while minimizing the likelihood of responses outside the prior that receive negative rewards. As a result, the trained policy tends to produce responses already present in the prior, constraining its reasoning ability within the boundaries of the base model. From this perspective, training RL models from a distilled model may temporarily provide a beneficial solution, as distillation helps inject a better prior.

**What it does.** Builds a causal chain from the training objective to the observed ceiling, each sentence one link, and hedges the opening claim with 'may'. It ends with a prediction the explanation makes, which also explains the paper's distillation result.

## 13. sandbox-escape (ICML 2026 Oral), Sec 6.2, paragraph 1

> The longer runs surfaced a failure mode absent from our original evaluation: models occasionally crashed the sandbox while attempting exploits, leaving the agent unable to issue further tool calls. This is consistent with crashes being a low but non-negligible per-agent-step risk whose cumulative probability becomes noticeable only in extremely long runs. Correspondingly, we believe crashes were absent from the original evaluation because shorter trajectories and weaker models were less likely to reach the complex kernel and runtime exploit chains where these failures occurred.

**What it does.** Reports a new failure mode, offers a probabilistic account of why it appears only at long horizons ('consistent with'), and uses that account to explain its absence from the earlier runs. The mechanism covers both the new and the old observation.

## 14. shallow-safety (ICLR 2025 Outstanding Paper), Sec 2.2, paragraph 'Current Safety-aligned Models Exploit This Shortcut'

> As shown in Figure 1, for both the Llama and Gemma models, the KL divergence is significantly higher in the first few tokens than for later tokens. This suggests that most of the KL “budget” for the safety alignment in these models is spent on the first few prefix tokens. At the high level, this outcome can be attributed to the reason that the current safety alignment process does not encode any notion of the “depth" of the alignment. During SFT, the model is trained to mimic responses from human experts, but it is unnatural for humans to write any kind of examples that refuse a request after providing a harmful prefix; during RLHF, the model’s reward is computed on the responses generated by the model itself, but if the model learns to always generate refusal prefixes for some harmful instructions, the probability that the responses start with harmful prefixes is very low, and the model can hardly receive any penalty for exploiting the safety mode shortcut.

**What it does.** Moves from observation (figure) to interpretation (budget metaphor) to cause, then checks the cause against each training stage in turn. Explaining why each standard pipeline step fails to penalize the shortcut makes the finding feel inevitable.
