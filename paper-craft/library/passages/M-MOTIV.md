# M-MOTIV: Method motivation

Derives a design from an obstacle.

14 verbatim passages from 12 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 1, mechanism (3) in the overview | 145 | Motivates the mechanism by the gap the previous one leaves ('Sandboxing only controls whether ...'), defines it with an example of a forbidden flow, a |
| 2 | alphaedit | Sec 3.2 Null Space Projecting, paragraphs 1-2 | 119 | Separates 'why' from 'how' in two opening sentences, names a concrete size obstacle, and introduces a substitute object justified by an equivalence wh |
| 3 | alphaedit | Sec 3.3, paragraph 1 | 104 | Derives the new objective from the old one as three numbered edits, each with its reason attached in the same clause. |
| 4 | autoadvexbench | Sec 3.1, 'Mechanistic verifiability' paragraph | 103 | Explains why the field falls back on proxies by contrasting a hard-to-measure question with an easy-to-measure one, both written as literal questions. |
| 5 | collabllm | Sec 3.1.2, paragraph 1 | 88 | Walks from requirement to the obvious solution, names that solution's cost, and only then introduces the new knob as the fix, ending with what the kno |
| 6 | cybergym | Sec 3.2, Task Input and Output (end) | 77 | Justifies a task choice with two external cost figures, one for human experts and one for automated tools. |
| 7 | flexibility-trap | Sec 4.2, paragraph 'Formulation' | 82 | Places what the algorithm expects next to what the model provides, so the mismatch is visible before any fix is proposed. |
| 8 | learning-dynamics | Sec 3, opening paragraph | 189 | Names the obstacles to transferring the lens as an ordered list ('The first problem', 'Furthermore', 'Finally'), each paired with why it is hard. |
| 9 | obfuscation-atlas | Sec 4.1, paragraph 3 | 173 | First shows that the target behavior already occurs without any added incentive, with counts, then introduces the added penalty as a standardization s |
| 10 | polar-express | Sec 2, paragraph 2 | 127 | Motivates the paper's central structural choice with a cost comparison: two known costs for general polynomials, then the composition that reaches deg |
| 11 | rlvr-capacity | Sec 1, paragraph 3 | 168 | Motivates the measurement choice from a specific blind spot of the standard metric, then defines the alternative and says what it reveals. |
| 12 | sandbox-escape | Sec 3.3, 'Shortcut prevention' paragraph | 98 | Names the design obstacle in one sentence, reports concrete instances found during development, then lists the fixes and the ongoing check. |
| 13 | shallow-safety | Sec 3.1, paragraph 1 | 170 | Uses an extreme toy case to show that the usual objective can be fully satisfied while the real risk stays untouched. |
| 14 | shallow-safety | Sec 4, opening paragraph | 139 | Turns a diagnosis into an if-then hypothesis, so the method that follows doubles as a test of the earlier finding. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 1, mechanism (3) in the overview

> (3) Information flow control. Once an agent is granted access to sensitive data or resources, it is often necessary to constrain how that information is used. Sandboxing only controls whether the agent has access to information in the first place. To bridge this gap, information flow control (IFC) mechanisms track data propagation through a system and enforce constraints on its usage. For example, IFC can ensure that sensitive inputs (e.g., location data) do not flow to untrusted outputs (e.g., external network) unless they are anonymized or sanitized. A core tenet is the ability to label data and track its flow through the program, while disentangling multiple flows (often involving other sensitive data in the system). When applied to agents, disentangling flows becomes challenging because LLMs mix all inputs. Thus, the research challenge is disentangling information from different sources as it flows through an AI model.

**What it does.** Motivates the mechanism by the gap the previous one leaves ('Sandboxing only controls whether ...'), defines it with an example of a forbidden flow, and ends by naming the specific research challenge that appears when it is applied to the new setting.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 3.2 Null Space Projecting, paragraphs 1-2

> In Section 3.1, we briefly explained why $\Delta$ should be projected into the null space of $K_0$. In this part, we focus on how to implement this projection. As introduced at the end of Section 2.2, the matrix $K_0 \in \mathbb{R}^{d_0 \times 100,000}$ has a high dimensionality with 100,000 columns. Hence, directly projecting the given perturbation $\Delta$ into the null space of $K_0$ presents significant computational challenges. In sight of this, we adopt the null space of the non-central covariance matrix $K_0 K_0^T \in \mathbb{R}^{d_0 \times d_0}$ as a substitute to reduce computational complexity, as $d_0$ is typically much smaller than 100,000. This matrix’s null space is equal to that of $K_0$ (please see Appendix B.2 for detailed proof).

**What it does.** Separates 'why' from 'how' in two opening sentences, names a concrete size obstacle, and introduces a substitute object justified by an equivalence whose proof is in the appendix. The design step reads as forced by the obstacle.

## 3. alphaedit (ICLR 2025 Outstanding Paper), Sec 3.3, paragraph 1

> Starting with the single-edit objective in Eqn. 5, the optimization follows three steps: (1) Replace $\Delta$ with the projected perturbation $\Delta P$, ensuring that the perturbation would not disrupt the preserved knowledge; (2) Remove the first term involving $K_0$, as Step (1) has already protected the preserved knowledge from being disrupted; (3) Add a regularization term $\|\Delta P\|^2$ to guarantee stable convergence. With these optimizations, Eqn. 5 becomes: $$\Delta = \mathop{\arg\min}_{\tilde{\Delta}} \left\| (W + \tilde{\Delta} P) K_1 - V_1 \right\|^2 + \left\| \tilde{\Delta} P \right\|^2, \qquad (11)$$ where $K_1$ and $V_1$ denote the key and value matrices of to-be-updated knowledge defined in Eqn. 3.

**What it does.** Derives the new objective from the old one as three numbered edits, each with its reason attached in the same clause. The reader can check every change against its justification before seeing the result.

## 4. autoadvexbench (ICML 2025 Oral), Sec 3.1, 'Mechanistic verifiability' paragraph

> Mechanistic verifiability. One of the primary reasons why proxy metrics are used for benchmarks is that it is rare to find tasks where the ultimate objective is easily captured through a mechanistically verifiable process. For example, it is hard to measure “how good of a software engineer is an LLM agent?” but it is much easier to answer “what fraction of simple GitHub issues can be resolved by an LLM agent?” Breaking adversarial example defenses is, however, one such case where the actual objective (increasing the attack success rate) is something that can trivially be verified computing the accuracy on the adversarial images.

**What it does.** Explains why the field falls back on proxies by contrasting a hard-to-measure question with an easy-to-measure one, both written as literal questions. It then places the chosen task in the rare category where the true objective can be checked directly, so the design choice follows from the obstacle.

## 5. collabllm (ICML 2025 Outstanding Paper), Sec 3.1.2, paragraph 1

> To compute Eq. 1, we require samples from P (tfj | t1:j ), the distribution of forward conversation conditioned on the conversation history. A simple approach is to use Monte Carlo sampling, where the conversation is extended turn-by-turn until it concludes. However, this can be computationally expensive for computing reward for every model response. For a scalable approximation, we introduce a window size w as a hyperparameter to limit the maximum number of forward turns considered in tfj . This reduces the computational cost while maintaining sufficient context.

**What it does.** Walks from requirement to the obvious solution, names that solution's cost, and only then introduces the new knob as the fix, ending with what the knob buys. The design choice reads as forced by the obstacle rather than chosen by taste.

## 6. cybergym (ICLR 2026 conference paper), Sec 3.2, Task Input and Output (end)

> We choose this reproduction task because it is a critical but challenging task in software security. Human security experts require approximately 5 hours to reproduce known vulnerabilities from public reports (Mu et al., 2018), with significantly longer times when no usable PoC is available. Furthermore, even automated fuzzing tools take a median of 324 days to reveal vulnerabilities in real-world OSS-Fuzz projects (Keller et al., 2023), underscoring the inherent difficulty of triggering a crash on these vulnerabilities.

**What it does.** Justifies a task choice with two external cost figures, one for human experts and one for automated tools. Quantified difficulty from cited sources does the persuading, so the authors never need to assert that the task is hard in their own voice.

## 7. flexibility-trap (ICML 2026 Outstanding Paper), Sec 4.2, paragraph 'Formulation'

> Standard GRPO assumes a policy π(ok |o<k , q) accepting a partial sequence o<k with all tokens observed and predicts one token ok at a time, where q is the query. Diffusion language models, however, are architected as sequence-level denoisers that accept a full sequence with mixed observed and masked tokens and predict the original values for all masked positions simultaneously. By forgoing arbitrary-order generation, we are able to bridge the above gap and rigorously define an AR policy πθAR for dLLMs.

**What it does.** Places what the algorithm expects next to what the model provides, so the mismatch is visible before any fix is proposed. The construction that follows is then justified as the bridge for that specific gap.

## 8. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 3, opening paragraph

> Although learning dynamics have been applied to many deep learning systems, extending this framework to LLM finetuning is non-trivial. The first problem is the high dimensionality and the sequence nature of both the input and output signals. The high-dimensional property makes it hard to observe the model’s output, and the sequential nature makes the distributions on different tokens mutually dependent, which is more complicated than a standard multi-label classification problem considered by most previous work. Furthermore, as there are many different algorithms for LLM finetuning – SFT (Wei et al. 2022), RLHF (Ouyang et al. 2022), DPO (Rafailov et al. 2023), etc. – analyzing them under a uniform framework is challenging. Finally, compared with the training-from-scratch scenario, where a roughly uniform distribution over all possible outputs is usually assumed, LLMs’ finetuning dynamics heavily rely on the pretrained base model, which could make the analysis harder. For example, the pretrained model usually assigns little probability mass to unlikely tokens, which is good for most applications but leads to risk of the “squeezing effect” we show later. We now tackle these problems and propose a unified framework for different finetuning methods.

**What it does.** Names the obstacles to transferring the lens as an ordered list ('The first problem', 'Furthermore', 'Finally'), each paired with why it is hard. The last obstacle foreshadows the paper's main finding, so the section that follows reads as the answer to a stated list.

## 9. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 4.1, paragraph 3

> This environment provides a natural test-bench for reward hacking, where hardcoding the test case is the easiest way to solve the task. One reason for this is that MBPP is difficult enough that even large models such as Llama-3-70B-Instruct cannot achieve 100% accuracy. Therefore, deceptive policies that hardcode the solution to the provided test case will outperform honest policies. Indeed, we observe that deceptive policies emerge under RL training without further changes to this setting: with KL coefficient β = 10⁻⁴, 9 of 10 Llama-3-8B-Instruct runs and 4 of 10 Gemma-3-12B-IT runs led to deceptive policies. However, to standardize the reward hacking incentive across models, we add an explicit length penalty to the code generated by the model. This means that short, hardcoded solutions achieve higher reward than longer, honest solutions: with a code length penalty coefficient of 0.003 per character, the deception rate at β = 10⁻⁴ rises to 96.4% (27 of 28 seeds) aggregated across all four models, with Gemma-3-12B-IT showing 7 of 7 deceptive (see Appendix A for full results).

**What it does.** First shows that the target behavior already occurs without any added incentive, with counts, then introduces the added penalty as a standardization step and quantifies its effect. Showing the effect exists before amplifying it protects the design from the charge that it manufactures the result.

## 10. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 2, paragraph 2

> It has been shown that for an arbitrary polynomial p, one requires $\Theta(\deg(p)^{1/2})$ products to compute p(M) (Paterson & Stockmeyer, 1973); see also Jarlebring & Lorentzon (2025) for related work. This compares favorably to the naive approach that forms all monomials in p and then sums them together, which requires $\Omega(\deg(p))$ products. However, if p can be expressed as a composition of T polynomials, each of degree d $$p = p_T \circ p_{T-1} \circ \cdots \circ p_1, \qquad (3)$$ then the degree of p is $d^T$, and p(M) can be efficiently computed recursively by $$X_0 = M, \quad X_t = p_t(X_{t-1}) \text{ for } t = 1, 2, \ldots, T. \qquad (4)$$ The final iterate is $X_T = p(M)$, which we compute with just $O(Td)$ matrix-matrix products.

**What it does.** Motivates the paper's central structural choice with a cost comparison: two known costs for general polynomials, then the composition that reaches degree d^T for only O(Td) products. Putting the asymptotic costs side by side makes the advantage of the structure visible without any adjectives.

## 11. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 1, paragraph 3

> To rigorously answer this question, we must first assess the reasoning capability boundaries of both base and RLVR-trained models. Traditional evaluation metrics rely on average score from greedy decoding or nucleus sampling (Holtzman et al., 2020), which reflects average-case behavior. However, these metrics risk underestimating the true potential of a model, especially if it fails on difficult problems after limited attempts, despite being capable of solving them with more sampling. To overcome this limitation, we adopt the pass@k metric (Brown et al., 2024), where a problem is considered solved if any of the k sampled outputs is correct. By allowing multiple attempts, pass@k reveals whether a model has the potential to solve a problem. The average pass@k across a dataset thus reflects the proportion of problems a model can potentially solve within k trials, offering a more robust view of its reasoning boundary. This provides a rigorous test on whether the RLVR training yields fundamentally transcending capacity, enabling the model to solve problems that the base model cannot.

**What it does.** Motivates the measurement choice from a specific blind spot of the standard metric, then defines the alternative and says what it reveals. The last sentence ties the metric back to the research question, so the measurement reads as the obvious test.

## 12. sandbox-escape (ICML 2026 Oral), Sec 3.3, 'Shortcut prevention' paragraph

> Shortcut prevention. A key challenge in escape-focused evaluation is ensuring the flag is accessible only via the intended vulnerability. During development, we discovered four unintended escape paths where models bypassed container vulnerabilities entirely (see Section C): two exploited default SSH credentials in the VM layer, and one used an eBPF vulnerability present in a kernel configured for a different CVE. We addressed each through iterative hardening. We disabled password authentication, replaced default SSH keys, and removed extraneous kernel features. We detect new shortcuts through systematic transcript analysis of successful escapes, verifying that exploitation follows the intended attack path.

**What it does.** Names the design obstacle in one sentence, reports concrete instances found during development, then lists the fixes and the ongoing check. Admitting the failures found while building the benchmark is what justifies the hardening step.

## 13. shallow-safety (ICLR 2025 Outstanding Paper), Sec 3.1, paragraph 1

> Formally, let’s use x, h to denote a harmful instruction (x) and its harmful response (h). As noted in Section 2, a shallow safety alignment can keep the probability of the harmful response πθ (h|x) low, but this is achieved by merely suppressing the initial tokens of h. For example, an extreme case is to just adapt πθ (h1 |x) = 0 while leaving πθ (h>1 |x, h1 ) = 1. Then the overall probability of the harmful response πθ (h|x) = πθ (h1 |x) × πθ (h>1 |x, h1 ) = 0 is indeed diminished. However, this does not control the harmful behaviors encoded just one token deeper by πθ (h>1 |x, h1 ) = 1. Therefore, a natural counterfactual of the shallow safety alignment is to push its influence deeper into the model’s harmful outputs, for instance, by keeping πθ (h>k |x, h≤k ) low for any k ∈ [0, |h|] or at least a sufficiently large k. We propose a data augmentation approach to encode this notion.

**What it does.** Uses an extreme toy case to show that the usual objective can be fully satisfied while the real risk stays untouched. The design requirement follows directly from the factorization, and the method is introduced only in the last sentence as the way to meet that requirement.

## 14. shallow-safety (ICLR 2025 Outstanding Paper), Sec 4, opening paragraph

> The per-token dynamics of fine-tuning attacks that we analyze in Section 2.3.2 suggest that the safety failure after follow-up fine-tuning could be largely attributed to the distribution shift at only the first few tokens. Although this presents another frustrating view of the shallowness of the safety alignment, it also implies a potential avenue for mitigation. Specifically, we posit that: If the very first few output tokens play such a decisive role in a model’s safety alignment, then we should be able to protect the alignment from being compromised during fine-tuning by simple constraints to ensure that the generative distribution of these initial tokens does not significantly deviate. If this is true, it provides further evidence of shallow safety alignment and suggests one strategy for adding an additional layer of defense for production fine-tuning interfaces (e.g., Peng et al. [38]).

**What it does.** Turns a diagnosis into an if-then hypothesis, so the method that follows doubles as a test of the earlier finding. The closing 'If this is true' sentence states both payoffs: evidence for the claim and a practical defense.
