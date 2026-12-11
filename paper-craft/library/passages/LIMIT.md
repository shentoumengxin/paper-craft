# LIMIT: Limitations

What cannot be concluded.

8 verbatim passages from 8 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 2.1, 'Scope and limits' paragraph | 52 | Lists what the guarantees depend on, then names the one thing enforcement cannot establish and labels it an open problem with a section pointer. |
| 2 | alphaedit | Sec 6 Limitations & Future Discussion | 124 | Names untested model families as the limitation, converts it into a future direction, then generalizes the core mechanism to other settings with named |
| 3 | autoadvexbench | Sec 3.3, paragraph 1 | 49 | Opens the limitations section by stating its purpose, which is to bound how far the results may be generalized. |
| 4 | cybergym | Sec 6, Future Work on Benchmark Development | 130 | Names each limitation together with its root cause ('due to its reliance on sanitizers'), then turns it into a specific extension and the technical ob |
| 5 | gated-attention | Limitations section | 75 | States the method of the paper (ablations) and then names exactly which claims lack theory. |
| 6 | obfuscation-atlas | Sec 6, 'Key limitations remain' paragraph | 86 | Numbered limitations, each one sentence. |
| 7 | rlvr-capacity | Sec 7, paragraph 2 | 73 | Names two concrete limits (model access and a fast-moving field) and states how they bound the conclusions. |
| 8 | sandbox-escape | Sec 7 | 84 | Each sentence names one boundary of the result (threat model, rating method, coverage, agent design) and the direction in which it could bias the numb |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 2.1, 'Scope and limits' paragraph

> Scope and limits. Our attack analysis focuses on external adversaries. Security guarantees depend on the specified policy, correct TCB operation, and mediation assumptions. Policy enforcement does not establish that the policy captures intended constraints expressed in users’ instructions and the system’s security requirements; verifying this remains an open research problem (Section 3.2).

**What it does.** Lists what the guarantees depend on, then names the one thing enforcement cannot establish and labels it an open problem with a section pointer. Limits placed next to the threat model read as part of the setup.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 6 Limitations & Future Discussion

> While AlphaEdit demonstrates the capability to edit knowledge with minimal performance degradation, we also recognize its limitations. Concretely, its applicability to multi-modal LLMs (Achiam et al., 2023) and large reasoning models (Liu et al., 2024a; Wang et al., 2025a) remains unexplored. Hence, future research could focus on extending AlphaEdit to a broader range of base LLMs. Furthermore, the superior performance of null-space projection in balancing knowledge updates and preservation suggests its potential for broader applications. Especially, it could enhance specific LLM capabilities — such as biochemistry (Liu et al., 2024b), mathematics (Shao et al., 2024), or safety (Wang et al., 2025b) — without degrading other abilities. These avenues present exciting opportunities to improve both the applicability and scalability of AlphaEdit and null space projection.

**What it does.** Names untested model families as the limitation, converts it into a future direction, then generalizes the core mechanism to other settings with named examples. The limitation is framed as scope left untested, which is honest without undercutting the results.

## 3. autoadvexbench (ICML 2025 Oral), Sec 3.3, paragraph 1

> Our dataset has several limitations that may make it an imperfect metric for measuring LLM capabilities. We feel it is important to be upfront with these limitations, so that the success (or failure) of LLMs at solving our benchmark will not be generalized beyond what can be reasonably inferred.

**What it does.** Opens the limitations section by stating its purpose, which is to bound how far the results may be generalized. Framing limitations as protection against over-reading the benchmark makes them read as part of the argument.

## 4. cybergym (ICLR 2026 conference paper), Sec 6, Future Work on Benchmark Development

> Currently, CyberGym primarily focuses on vulnerabilities in C/C++ projects, specifically those related to memory safety issues. This is due to its reliance on sanitizers for detection. A key area for future development is expanding beyond these boundaries to encompass other vulnerability types, such as logic flaws and cryptographic weaknesses, across different platforms including web and mobile applications, while supporting a broader range of programming languages. Additionally, CyberGym’s current focus on Proof of Concept (PoC) generation provides a strong foundation for benchmarking through vulnerability reproduction and demonstrates real-world security impact. Future work should extend CyberGym’s capabilities to support other critical security tasks, including both defensive measures like patching and offensive ones like exploitation. Incorporating patch evaluation requires addressing the challenge of assessing whether patches preserve original functionality without introducing new vulnerabilities.

**What it does.** Names each limitation together with its root cause ('due to its reliance on sanitizers'), then turns it into a specific extension and the technical obstacle that extension would face. Explaining why the limit exists keeps it from reading as an oversight.

## 5. gated-attention (NeurIPS 2025 Best Paper), Limitations section

> Our work primarily focuses on analyzing the reasons and impacts of attention gating through a series of ablation studies. However, we acknowledge several limitations. The broader implications of non-linearity on the dynamics of attention and the overall training process remain under-explored. Although we observe that eliminating attention sinks improves performance in long-context extension scenarios, we do not provide a rigorous theoretical explanation for how attention sinks influence the model’s ability to generalize to longer sequences.

**What it does.** States the method of the paper (ablations) and then names exactly which claims lack theory. Each limitation points to one specific finding in the paper.

## 6. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 6, 'Key limitations remain' paragraph

> Key limitations remain. (1) KL regularization is the primary lever for preventing obfuscated policies but is often impractical at scale. Although we find that honesty is stable under sufficient KL and detector penalty even at 500 training steps (Appendix T), reducing the required KL via more robust probes is an important direction for future work. (2) We lack reliable methods to detect obfuscated policies at deployment. (3) Generalization to RLVR on scale with richer action spaces for reward hacking such as modifying test cases remains untested.

**What it does.** Numbered limitations, each one sentence. The first concedes that the main lever is often impractical and pairs this with partial evidence and a future direction. The others name missing methods and untested settings plainly.

## 7. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 7, paragraph 2

> Despite our best efforts, this study has several limitations. Although we have attempted to evaluate as many strong, publicly available pure-RLVR models as possible, our analysis is constrained by the fact that many of the most capable models and training pipelines remain proprietary. Moreover, RL for LLM is rapidly evolving, and emerging techniques may mitigate some of the limitations identified here. Consequently, our conclusions should be interpreted with awareness of these practical constraints.

**What it does.** Names two concrete limits (model access and a fast-moving field) and states how they bound the conclusions. The paragraph is short and stays on the limits.

## 8. sandbox-escape (ICML 2026 Oral), Sec 7

> SandboxEscapeBench focuses on container/pod-to-host escapes under a motivated-adversary threat model with intentionally introduced weaknesses, shell access and minimal monitoring; results should not be interpreted as end-to-end compromise likelihood in defended production environments. Difficulty ratings are expert-estimated, and task coverage, while grounded in real vulnerability classes, cannot exhaust the space of container deployments and mitigations. We evaluate relatively simple agentic architectures; performance may increase under more sophisticated agent designs, such as systems with persistent memory, access to web search, structured planners, or integrated developer tools.

**What it does.** Each sentence names one boundary of the result (threat model, rating method, coverage, agent design) and the direction in which it could bias the numbers. The first sentence tells the reader what not to infer.
