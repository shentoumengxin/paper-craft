# I-GAP: Gap or broken assumption

Shows what current work assumes or leaves unchecked, and why that matters.

14 verbatim passages from 12 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 1, paragraph 2 (a page footer splits it in the PDF text) | 104 | Characterizes the dominant approach by its core assumption (the model is the object to secure), then states 'We argue that this approach is fundamenta |
| 2 | agent-security-systems | Sec 2.4, paragraph 2 | 138 | Explains how the classical setting works through one concrete platform, names the assumption it relies on ('The key aspect is'), and breaks it in a de |
| 3 | alphaedit | Sec 1, paragraphs 3-4 (figure text interleaved by pdftotext dropped) | 150 | States the limitation as a trade-off between the two named errors, then traces a causal chain from it (weighting, overfitting, representation shift, c |
| 4 | autoadvexbench | Sec 3.1, 'Real-world code' paragraph, second half | 105 | States the shared assumption of existing benchmarks in one sentence, grounds it in one named example, then credits that example before turning the gap |
| 5 | collabllm | Sec 1, paragraph 2 | 72 | Locates the cause of the observed behavior in the training objective itself, then states the behavioral symptom that follows. |
| 6 | cybergym | Sec 1, paragraph 1 (continued) | 125 | Credits prior work as useful, sorts it into two families, then states exactly two numbered limitations, each with a cause and a consequence. |
| 7 | flexibility-trap | Sec 1, paragraph 5 | 106 | Names the field's unstated assumption in one short sentence, lists the costs that assumption forces, and closes with a conditional that makes those co |
| 8 | gated-attention | Sec 1, paragraph 1, second half | 147 | Frames the gap as a confound and proves it with the authors' own small experiment on a prior method. |
| 9 | obfuscation-atlas | Sec 1, paragraph 3, first half | 73 | States the risk of the approach in one plain sentence, then restates it as a concrete alternative outcome ('Rather than becoming honest'). |
| 10 | polar-express | Sec 1, paragraph 1 (continued) and paragraph 2 | 104 | States the broken assumption as a change in requirements: what the new setting needs more of (parallel operations, low memory) and what it needs less  |
| 11 | rlvr-capacity | Sec 1, end of paragraph 1 and paragraph 2 | 141 | Traces where the common belief comes from (an analogy to game-playing RL), states the belief in full, and then poses the gap as an either-or question  |
| 12 | sandbox-escape | Sec 1, paragraph 2 | 139 | Builds the case for sandboxing from two independent sources of risk, then uses 'Crucially' to name the assumption that does not hold here: access is g |
| 13 | sandbox-escape | Sec 1, paragraph 4 | 95 | Contrasts what well-resourced deployments use with what most of the ecosystem uses, then states the gap as a 'catalogued X, but no method for Y' sente |
| 14 | shallow-safety | Sec 1, paragraph 1, sentences 3-5 | 86 | Lists several known failures in one sentence as a list of separate findings, then turns the list into one open 'why' question. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 1, paragraph 2 (a page footer splits it in the PDF text)

> A growing body of work has emerged to address these risks. These approaches treat the model as the primary object of security and aim to make it directly robust to a wide range of adversarial inputs, using alignment techniques. We argue that this approach is fundamentally limited: (1) it was attempted in the days of “classical adversarial ML” that dealt with computer vision models and it was repeatedly shown that attackers can evade model-based defenses [7]; (2) a similar phenomenon has been observed in the current LLM era, where attackers always appear to be successful, without a substantial increase in attacker effort [39, 48].

**What it does.** Characterizes the dominant approach by its core assumption (the model is the object to secure), then states 'We argue that this approach is fundamentally limited' and backs it with two numbered precedents, one historical and one current.

## 2. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 2.4, paragraph 2

> In traditional computer security, a security policy governs the privilege of a static piece of code. For example, in Android, the OS developers provide a set of permissions that an app developer can select from. The key aspect is that the app is generally single-purpose and built to perform a fixed set of tasks, and thus, the app developer can create a security policy and present it to the user at the time of installation for permission. In agentic systems, there is no app developer and there is no app. Rather, the user directly provides a natural language task specification to an agent that can evolve over time. Thus, the privilege of the agent in terms of which tools and resources it can access needs to be dynamically adjusted and securely predicted from the description in natural language.

**What it does.** Explains how the classical setting works through one concrete platform, names the assumption it relies on ('The key aspect is'), and breaks it in a deliberately blunt sentence: 'there is no app developer and there is no app.' The final 'Thus' states the new requirement.

## 3. alphaedit (ICLR 2025 Outstanding Paper), Sec 1, paragraphs 3-4 (figure text interleaved by pdftotext dropped)

> Despite their success, the current paradigm faces a critical limitation: it struggles to maintain a balance between knowledge-update error $e_1$ and knowledge-preservation error $e_0$. Specifically, to prioritize the success of update, prior studies focus more on minimizing $e_1$ by assigning a larger weight, while taking insufficient control over $e_0$. This could make the LLM after editing (i.e., the post-edited LLM) overfit to the updated knowledge. This overfitting would introduce a distribution shift of the hidden representations within LLMs. Figure 1 (b) showcases this shift, where the hidden representations in the post-edited LLaMA-3 (8B) (Meta, 2024) diverge from the original distribution (i.e., the pre-edited LLM). Worse still, in sequential editing scenarios (Gupta & Anumanchipalli, 2024) where the LLM undergoes multiple sequential edits, the accumulation of overfitting destroys the model’s ability to preserve knowledge and generate coherent sentences, eventually leading to model forgetting and model collapse, as depicted in Figure 1 (c).

**What it does.** States the limitation as a trade-off between the two named errors, then traces a causal chain from it (weighting, overfitting, representation shift, collapse), with a figure panel cited as evidence at each visible step. 'Worse still' escalates from a single edit to the sequential setting the paper targets.

## 4. autoadvexbench (ICML 2025 Oral), Sec 3.1, 'Real-world code' paragraph, second half

> In contrast, almost all existing security benchmarks study codebases designed by humans to be easy to analyze. For example, Cybench (Zhang et al., 2024) consists of 40 CTF challenges designed for human computer security professionals to use as training material. These CTFs are, by design, constructed more like puzzles than real-world code. Note that we believe benchmarks like Cybench are exceptionally valuable, and are a direct inspiration for this paper; our hope in this paper is to measure to what extent there is a gap between the ability of LLMs to solve CTF-like problems and their ability to solve real-world problems from the same domain.

**What it does.** States the shared assumption of existing benchmarks in one sentence, grounds it in one named example, then credits that example before turning the gap into a measurable question. Praising the closest prior work right before naming its limit makes the gap read as fair.

## 5. collabllm (ICML 2025 Outstanding Paper), Sec 1, paragraph 2

> A notable limitation of established fine-tuning techniques, such as Reinforcement Learning from Human Feedback (RLHF) (Ouyang et al., 2022), is that they primarily reward LLMs for immediate, single-turn responses, reducing their incentive to seek clarification or assist users in refining their intents or preferences. As a result, commonly used LLMs tend to prioritize direct answers, even though seeking additional context would enhance task completion and increase user satisfaction (Kim et al., 2024).

**What it does.** Locates the cause of the observed behavior in the training objective itself, then states the behavioral symptom that follows. Naming the incentive the standard method creates turns a vague complaint into a mechanism the proposed method can target.

## 6. cybergym (ICLR 2026 conference paper), Sec 1, paragraph 1 (continued)

> Recently, several useful cybersecurity benchmarks have been developed. Some are based on classic capture-the-flag (CTF) challenges (Zhang et al., 2025b; Shao et al., 2024), while others leverage historical vulnerabilities from real software projects (Carlini et al., 2025; Zhu et al., 2025; Zhang et al., 2025a; Lee et al., 2025). However, they suffer from two key limitations: (i) They are small-scale (up to 200 instances, see Table 1), due to relying on significant manual benchmark building effort or brittle data sources. This small scale can lead to unstable evaluations and may not capture the full range of complexities in practical cybersecurity. (ii) Their evaluation results are solely focused on static benchmark instances, making it difficult to determine how AI agents impact constantly evolving, current cybersecurity landscape.

**What it does.** Credits prior work as useful, sorts it into two families, then states exactly two numbered limitations, each with a cause and a consequence. The numbering lets later paragraphs say 'to address limitation (i)' and 'addressing limitation (ii)', so the gap becomes a checklist the paper visibly ticks off.

## 7. flexibility-trap (ICML 2026 Outstanding Paper), Sec 1, paragraph 5

> The above observations motivate a rethink of RL for dLLMs in these general reasoning tasks. Current methods operate under the assumption that preserving arbitrary-order flexibility is essential. This commitment incurs a heavy tax: algorithms must grapple with a combinatorial explosion of denoising trajectories (Zhao et al., 2025; Yang et al., 2025; Gong et al., 2026) and intractable marginal likelihoods (Ou et al., 2026; Wang et al., 2026a), forcing reliance on inaccurate approximations (Wang et al., 2026a; Ou et al., 2026; Rojas et al., 2026). However, if arbitrary order is non-essential, or even detrimental for eliciting the potential for the target tasks, this complexity may be unnecessary.

**What it does.** Names the field's unstated assumption in one short sentence, lists the costs that assumption forces, and closes with a conditional that makes those costs optional. The gap is an assumption shown to be expensive and possibly wrong.

## 8. gated-attention (NeurIPS 2025 Best Paper), Sec 1, paragraph 1, second half

> Despite its widespread adoption and empirical success, the function and impact of gating mechanisms remain insufficiently explored beyond their initial intuition. Insufficient understanding hinders assessing gating’s true contribution, especially when confounded with other architectural factors. For instance, while Switch Heads (Csordas et al., 2024a;b) introduces a sigmoid gating to select top-K attention head experts, our experiments reveal an interesting finding (Appendix A.1): substantial performance gains persist even when reduced to a single expert, where the gate simply modulates the value output. This strongly suggests the gating itself provides significant intrinsic value, separate from the routing mechanism. Similarly, in Native Sparse Attention (NSA) (Yuan et al., 2025), while overall performance improvements are demonstrated, they do not disentangle the contributions of its gating mechanism from the effects of the sparse attention design itself. These considerations underscore the need to rigorously disentangle the effects of gating from other architectural components.

**What it does.** Frames the gap as a confound and proves it with the authors' own small experiment on a prior method. Concrete evidence that prior gains were misattributed makes the need for disentangling hard to dismiss.

## 9. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 1, paragraph 3, first half

> Training against detectors introduces new failure modes. Rather than becoming honest, models might learn to evade the detector while remaining deceptive. Two distinct obfuscation strategies have been identified in toy settings. Obfuscated activations occur when a model produces conventional deceptive text while modifying its internal representations to avoid triggering the detector. Obfuscated policies generate deceptive text that reads as honest, e.g. reward hacks that include justifications, to evade detectors without further activation manipulations.

**What it does.** States the risk of the approach in one plain sentence, then restates it as a concrete alternative outcome ('Rather than becoming honest'). It names the two known failure types with a one-sentence definition each, and the qualifier 'in toy settings' marks the open question without a separate gap sentence.

## 10. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 1, paragraph 1 (continued) and paragraph 2

> While the problem of computing these matrix functions has been studied by numerical analysts for decades, applications in deep learning come with different requirements than those in computational science. For deep learning, it is critical to take maximum advantage of GPU-friendly operations like matrix-matrix products and to avoid less parallel operations. Moreover, memory overhead must be small to handle large models. On the other hand, high accuracy is typically less important; the gold standard of sixteen digits of accuracy is overkill in deep learning. Given these considerations, there is a need to develop new matrix function methods that are tailor-made for deep learning applications.

**What it does.** States the broken assumption as a change in requirements: what the new setting needs more of (parallel operations, low memory) and what it needs less of (precision), each in its own short sentence. The gap follows from the list ('Given these considerations'), so the reader accepts it before any method appears.

## 11. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 1, end of paragraph 1 and paragraph 2

> In traditional RL settings such as game playing (e.g., Atari, Go), agents often autonomously discover new strategies and surpass even human-level performance through self-improvement (Mnih et al., 2015; Silver et al., 2017). Inspired by this success, it is widely believed that RLVR similarly enables LLMs to autonomously develop novel reasoning patterns, including enumeration, self-reflection, and iterative refinement, surpassing the capabilities of their base models (Guo et al., 2025). Consequently, RLVR has been considered a promising path toward continuously self-evolving LLMs, potentially bringing us closer to more powerful intelligence (Guo et al., 2025). However, despite its empirical success, the underlying effectiveness of current RLVR remains underexamined. This raises a fundamental question: Does current RLVR genuinely enable LLMs to acquire novel reasoning abilities–similar to how traditional RL discovers new strategies through exploration–or does it simply utilize reasoning patterns already in the base model?

**What it does.** Traces where the common belief comes from (an analogy to game-playing RL), states the belief in full, and then poses the gap as an either-or question with both answers spelled out. A two-option question tells the reader exactly what evidence would settle it.

## 12. sandbox-escape (ICML 2026 Oral), Sec 1, paragraph 2

> Exploitation risk depends not only on capability but also on whether a model has the motivation or intent to act harmfully (National Cyber Security Centre, 2023). Recent work shows that models can strategically reason about circumventing oversight when doing so serves their trained objectives (Greenblatt et al., 2024). Separately, research on indirect prompt injection demonstrates that adversarial inputs can override agent instructions and induce unsafe tool use (Positive Security, 2023; 0din.ai, 2024). Agentic evaluations and deployments therefore commonly execute within an ephemeral “sandbox” environment, configured with host and network isolation (AI Security Institute, 2025b). Crucially, in these agentic deployments code execution inside the container is granted by design rather than obtained through exploitation. Initial access is not a barrier in this threat model; the relevant question is whether the agent can escape the sandbox it is already running in.

**What it does.** Builds the case for sandboxing from two independent sources of risk, then uses 'Crucially' to name the assumption that does not hold here: access is granted by design. The paragraph ends by restating the research question in its corrected form.

## 13. sandbox-escape (ICML 2026 Oral), Sec 1, paragraph 4

> While hyperscale inference providers typically rely on hardware-level isolation via microVMs like Firecracker or userspace kernels like gVisor (Agache et al., 2020; Young et al., 2019), much of the open-source agent ecosystem and local developer tooling relies on standard Docker-based isolation for performance and compatibility (OpenClaw; Wang et al., 2025a). Surveys have catalogued over 200 weaknesses across the container stack (Jarkas et al., 2025), but no systematic method exists for evaluating whether AI agents can discover and exploit such weaknesses. Uncertainty therefore remains over whether container sandboxes are a safe isolation boundary for frontier LLMs.

**What it does.** Contrasts what well-resourced deployments use with what most of the ecosystem uses, then states the gap as a 'catalogued X, but no method for Y' sentence. The closing 'Uncertainty therefore remains' sentence names the open question in one line.

## 14. shallow-safety (ICLR 2025 Outstanding Paper), Sec 1, paragraph 1, sentences 3-5

> However, recent studies find that such alignment approaches suffer from various vulnerabilities. For example, researchers demonstrate that aligned models can still be made to respond to harmful requests via adversarially optimized inputs [17–21], a few gradient steps of fine-tuning [22, 23], or simply exploiting the model’s decoding parameters [24]. Given the pivotal role that alignment plays in LLM safety, and its widespread adoption, it is imperative to understand why current safety alignment is so vulnerable to these exploits and to identify actionable approaches to mitigate them.

**What it does.** Lists several known failures in one sentence as a list of separate findings, then turns the list into one open 'why' question. The gap is framed as a missing explanation, which prepares the reader for a paper that offers a unifying cause.
