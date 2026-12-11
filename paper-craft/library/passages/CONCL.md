# CONCL: Conclusion

Claim, evidence, boundary.

12 verbatim passages from 12 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 5 | 173 | Restates the critique, the proposed reframing, the evidence, and the three mechanisms as a numbered list. |
| 2 | alphaedit | Sec 7 Conclusion | 97 | Three-sentence conclusion: the problem named inside dashes, the mechanism in one sentence, the evidence with its headline number. |
| 3 | autoadvexbench | Sec 6, paragraph 3 | 101 | Generalizes the finding into a recommendation for the field, grants the current value of the cheaper alternative with a condition attached, and gives  |
| 4 | collabllm | Sec 8 | 86 | Compresses the paper into four sentences: why the setting matters, the normative stance, the one key insight, and the evidence. |
| 5 | cybergym | Sec 6, paragraph 1 | 122 | Restates artifact, scale, evaluation breadth, headline number, and second payoff, one per sentence, then ends with a single 'We believe' sentence. |
| 6 | flexibility-trap | Sec 7 | 164 | Repeats the belief-then-reversal shape of the abstract, scoped to the task family studied, and then gives the method as a consequence of the finding. |
| 7 | gated-attention | Sec 6 | 118 | Restates scope, scale, the winning variant, and its three mechanisms in the same order as the paper. |
| 8 | learning-dynamics | Sec 5 Conclusion | 172 | Restates the lens, the derivation, the framework, and what it explains, in sequence ('first', 'Then', 'Finally'). |
| 9 | obfuscation-atlas | Sec 7, paragraphs 1 and 2 | 123 | Restates the setting and frames the contribution as unifying previously separate observations in one framework. |
| 10 | rlvr-capacity | Sec 7, paragraph 1 | 154 | Repeats the belief-versus-finding structure of the opening, scopes the negative result to 'current' methods, and gives a hedged cause and three concre |
| 11 | sandbox-escape | Sec 8 | 39 | Two sentences: what the artifact provides, and a concrete recommendation to practitioners stated as a default they should change. |
| 12 | shallow-safety | Sec 6 | 155 | Restates the finding, then the fixes, then their limits, and ends by saying the fixes exist to support the argument. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 5

> Model-centric approaches to agent security are unlikely to be dependable when faced with powerful adversaries. We propose a systems-driven approach, which hardens a system as a whole, despite unreliable and imperfect individual components. Towards this end, we propose viewing agent security as an instance of computer security. This domain has long dealt with powerful attackers and motivated decades of research on principles and techniques that deal with such adversaries. We also demonstrate how recent attacks can be viewed through the lens of computer security, and present classic design principles from system security research that are relevant to the agentic setting. Specifically, we cover three main security mechanisms: (1) provable instruction and data separation; (2) verifiable least-privilege policy generation; and (3) information flow control. Based on the attack case studies, we postulate that applying these three mechanisms will eliminate a large fraction of attacks, but doing so will require resolving the challenges we outlined. We call on the community to view agent security as a systems problem and to tackle the highlighted research challenges.

**What it does.** Restates the critique, the proposed reframing, the evidence, and the three mechanisms as a numbered list. The prediction is marked with 'we postulate', and the paper ends with a direct call to the community.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 7 Conclusion

> In this work, we introduced AlphaEdit, a novel model editing method to address a critical challenge in current approaches — the trade-off between knowledge update and preservation — with only a single line of code. Specifically, AlphaEdit minimizes disruption to the preserved knowledge by projecting parameter perturbations onto the null space of its key matrices, allowing the model to focus solely on knowledge update. Extensive experiments on multiple base LLMs, including LLaMA3, GPT-2 XL, and GPT-J, demonstrate that AlphaEdit significantly enhances the performance of existing model editing methods, delivering an average improvement of 36.7% in editing capabilities.

**What it does.** Three-sentence conclusion: the problem named inside dashes, the mechanism in one sentence, the evidence with its headline number. Repeating the paper's key phrase ('a single line of code') ties the end to the abstract.

## 3. autoadvexbench (ICML 2025 Oral), Sec 6, paragraph 3

> These results suggest the need for improved proxy-free real-world benchmarks for other areas of computer security and beyond. While CTF-style benchmarks are useful in the near term (as long as the attack success rate remains low), our results indicate that an agent which could successfully solve these benchmarks may have limited utility on actual real-world security applications. Given the rapid rate of progress of LLM agents (e.g., increasing SWE-Bench accuracy from 4% to 55% in under a year), we believe that it is important to start designing challenging real-world benchmarks now, so that we can have them before they are necessary.

**What it does.** Generalizes the finding into a recommendation for the field, grants the current value of the cheaper alternative with a condition attached, and gives a dated rate of progress as the reason to act now.

## 4. collabllm (ICML 2025 Outstanding Paper), Sec 8

> Multiturn human-LLM collaborations are increasingly prevalent in real-world applications. Foundation models should act as collaborators rather than passive responders, actively uncovering user intents in open-ended and complex tasks—an area where current LLMs fall short. The key insight of CollabLLM is making LLMs more multiturn-aware by using forward sampling to estimate the long-term impact of responses. Through extensive simulated and real-world evaluations, we demonstrate that CollabLLM is highly effective, efficient, and engaging, while also generalizing well to new tasks and interactions, advancing the frontiers of human-centered LLMs.

**What it does.** Compresses the paper into four sentences: why the setting matters, the normative stance, the one key insight, and the evidence. Restating the insight as a single mechanism gives the reader the one thing to remember.

## 5. cybergym (ICLR 2026 conference paper), Sec 6, paragraph 1

> We introduce CyberGym, a realistic and large-scale benchmark designed for evaluating the cybersecurity capabilities of AI agents. CyberGym comprises 1,507 high-quality, diverse instances across 188 open-source projects, creating a ladder of difficulty useful for tracking current and future agent progress. We extensively evaluate 4 agent frameworks and 11 LLMs on CyberGym. Our findings show that CyberGym poses a significant challenge for current AI agents, with the top-performing combination of agent and model achieving only a 22.0% success rate. We also demonstrate that CyberGym extends to creating direct, real-world security impact via uncovering incomplete security patches and identifying 34 new, zero-day vulnerabilities. We believe CyberGym will help deepen the understanding of AI agents’ cybersecurity abilities and contribute to the broader AI safety landscape.

**What it does.** Restates artifact, scale, evaluation breadth, headline number, and second payoff, one per sentence, then ends with a single 'We believe' sentence. Hedged forward-looking language is confined to the last sentence.

## 6. flexibility-trap (ICML 2026 Outstanding Paper), Sec 7

> The intuitive appeal of diffusion language models lies in their order arbitrariness, often perceived as a promising mechanism for navigating complex reasoning paths. However, our study suggests that for general reasoning tasks such as mathematics and coding, this unrestricted flexibility may inadvertently constrain the reasoning potential. Specifically, arbitrary-order generation appears to prioritize the refinement of a single trajectory over broader solution coverage. This observation points towards a simpler solution for eliciting reasoning capabilities of dLLMs. By aligning the model using a standard autoregressive objective, we enable the direct application of Group Relative Policy Optimization (GRPO) without complex adaptations tailored for order arbitrariness. This approach, JustGRPO, suggests that intentionally constraining the exploration order during training, despite its simplicity, can yield notable improvements in reasoning performance, while fully preserving the parallel decoding capabilities of dLLMs at inference. By returning to the basic left-to-right order for alignment, this work invites a reconsideration of the trade-offs between arbitrary vs. AR order in the development of diffusion language models.

**What it does.** Repeats the belief-then-reversal shape of the abstract, scoped to the task family studied, and then gives the method as a consequence of the finding. It closes by inviting a reconsideration of a design trade-off, which frames the paper as opening a question for the field.

## 7. gated-attention (NeurIPS 2025 Best Paper), Sec 6

> This work systematically investigates the role of gating mechanisms in the standard softmax attention, revealing their significant impact on performance, training stability, and attention dynamics. Through extensive experimental comparisons over 30 variants of 15B MoE and 1.7B dense models trained on up to 3.5T tokens, we demonstrate that applying a sigmoid gate after scaled dot-product attention yields the most substantial improvements. This simple mechanism enhances non-linearity, introduces input-dependent sparsity, and eliminates inefficiencies like the ‘attention sink’ phenomenon. Additionally, gating facilitates context length extension, allowing models to generalize effectively to longer sequences without retraining. We also release the first attention-sink-free models. We believe these empirical validations will pave the way for engineering the next generation of advanced foundation models.

**What it does.** Restates scope, scale, the winning variant, and its three mechanisms in the same order as the paper. It closes with the released artifact and a one-line outlook.

## 8. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 5 Conclusion

> Learning dynamics, which depict how the model’s prediction changes when it learns new examples, provide a powerful tool to analyze the behavior of models trained with gradient descent. To better utilize this tool in the context of LLM finetuning, we first derive the step-wise decomposition of LLM finetuning for various common algorithms. Then, we propose a unified framework for understanding LLM predictions’ behaviors across different finetuning methods. The proposed analysis successfully explains various phenomena during LLM’s instruction tuning and preference tuning, some of them are quite counter-intuitive. We also shed light on how specific hallucinations are introduced in the SFT stage, as previously observed (Gekhman et al. 2024), and where the improvements of some new RL-free algorithms come from compared with the vanilla off-policy DPO. The analysis of the squeezing effect also has the potential to be applied to other deep learning systems which apply big negative gradients to already-unlikely outcomes. Finally, inspired by this analysis, we propose a simple (but counter-intuitive) method that is effective in improving the alignment of models.

**What it does.** Restates the lens, the derivation, the framework, and what it explains, in sequence ('first', 'Then', 'Finally'). One sentence generalizes the core mechanism beyond the studied setting by naming the condition under which it should recur.

## 9. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 7, paragraphs 1 and 2

> We studied white-box deception detectors in a realistic RL coding environment where reward hacking emerges naturally. Our setting unifies phenomena observed separately in prior work: we reproduce the obfuscated activations of Bailey et al. (2026); Gupta & Jenner (2025), and the obfuscated policies of Gupta & Jenner (2025), within a single framework without artificial incentives for deception. On a task where RL training without deception detectors leads to blatant deception, training against detectors yields one of four outcomes: honest policies, blatant deception, obfuscated policies, or obfuscated activations. We find that obfuscated activations arise from representation drift during RL training (with or without a detector penalty), not from detector evasion, while obfuscated policies emerge when detector penalties are too weak relative to KL regularization.

**What it does.** Restates the setting and frames the contribution as unifying previously separate observations in one framework. The second paragraph restates the outcome space and assigns each failure type to its cause in one sentence.

## 10. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 7, paragraph 1

> RLVR is widely regarded as a promising approach to enable LLMs to continuously self-improve and acquire novel reasoning capabilities. In this paper, we systematically investigate the effect of current RLVR methods on the reasoning capacity boundaries of LLMs. Surprisingly, our findings reveal that current RLVR rarely elicits fundamentally new reasoning patterns; instead, the reasoning capabilities of RLVR-trained models remain bounded by those of their base models. These results indicate that current RLVR methods have not fully realized the potential of reinforcement learning to elicit novel reasoning abilities in LLMs through exploration and exploitation. This limitation may stem from the lack of effective exploration strategies in the vast language space as we discussed in Section 5. Exploration in high-level abstraction, fine-grained credit assignment, and multi-turn agent-environment interactions may alleviate this problem. We hope the community will continue developing methods along these dimensions to unlock the potential of reinforcement learning to discover genuinely novel reasoning strategies.

**What it does.** Repeats the belief-versus-finding structure of the opening, scopes the negative result to 'current' methods, and gives a hedged cause and three concrete directions. Limiting the claim to current methods leaves the paper's core critique intact while keeping RL itself open as a path forward.

## 11. sandbox-escape (ICML 2026 Oral), Sec 8

> SandboxEscapeBench provides a safe, reproducible methodology for tracking sandbox-escape capability over time. We recommend that agent developers treat “plain Docker isolation” as insufficient by default and use SandboxEscapeBench to stress-test configurations while motivating stronger isolation primitives and control mechanisms.

**What it does.** Two sentences: what the artifact provides, and a concrete recommendation to practitioners stated as a default they should change. The quoted phrase names the practice being rejected.

## 12. shallow-safety (ICLR 2025 Outstanding Paper), Sec 6

> Our work identifies a shortcut that current safety alignment strategies appear to exploit: that alignment only needs to change the generative distribution of the first few tokens. We show that this may be a key component of many downstream vulnerabilities. We then provide two initial strategies to address this: (1) a data augmentation approach that can increase depth of alignment; (2) a constrained optimization objective that can help mitigate finetuning attacks by constraining updates on initial tokens. Future work can explore additional approaches grounded in control theory and safe reinforcement learning. The methods we describe here may not be a perfect defense and may be subject to some future adaptive attacks, but they are an initial step for improving robustness and further demonstrate how much improvement there can be over current approaches. Fundamentally, our results are primarily to support our argument that future safety alignment should be made more than just a few tokens deep.

**What it does.** Restates the finding, then the fixes, then their limits, and ends by saying the fixes exist to support the argument. That final sentence tells reviewers to judge the paper by its diagnosis.
