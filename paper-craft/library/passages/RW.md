# RW: Related work

Positions the paper by question and assumption.

10 verbatim passages from 10 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 3.2, paragraph 2 | 95 | Sorts prior work into two lines, gives each line's strength and its precondition or weakness, and ends with the one missing piece that would join them |
| 2 | collabllm | Sec 7, Prompting techniques paragraph | 123 | Groups prior work by approach, gives one representative example, names the structural limitation the whole group shares, and backs that limitation wit |
| 3 | cybergym | Sec 2, Coding Benchmarks for AI Agents, paragraph 2 | 120 | Positions the work against its nearest neighbor by conceding the overlap first, then naming two concrete differences in what the task demands. |
| 4 | flexibility-trap | Sec 6, end of paragraph 'Reinforcement learning for diffusion language models' | 73 | Credits the strongest prior work for what it solves, then positions the paper by the assumption those works share. |
| 5 | gated-attention | Sec 5.1, final part | 90 | Names the single closest prior work and states plainly what it already found. |
| 6 | obfuscation-atlas | Sec 3, 'Obfuscation phenomena' paragraph | 74 | Summarizes the closest prior work by the condition it shares ('evasion was the only viable strategy'), then states the consequence of that condition. |
| 7 | polar-express | Sec 1.2 Computing the Polar Factor, paragraph 2 | 134 | Sorts a long literature by one property that matters for the new setting (rational versus polynomial approximation), which explains in two sentences w |
| 8 | rlvr-capacity | Sec 6 | 190 | Acknowledges that others saw parts of the same effect and states for each one what it left out (scope, the base-to-RL relationship). |
| 9 | sandbox-escape | Sec 2.2, Container Security | 102 | Summarizes a neighboring literature by what it does (catalogues, measures, defends), states which part of it the paper borrows, and closes with one 'W |
| 10 | shallow-safety | Sec 5, paragraph 'Superficial Alignment Hypothesis and Per-token Effects of Alignment Fine-tuning' | 100 | Admits that prior work saw the same raw effect, then separates the papers by the question each one uses the effect to answer. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 3.2, paragraph 2

> Prior work proceeds along two lines. The first concerns deterministic enforcement given a formal policy: recent systems [9, 16, 19, 24, 32, 35, 41, 46, 67, 71] provide policy languages spanning capabilities, information-flow labels, and programmable rails, each yielding strong runtime guarantees conditioned on the correctness of the supplied policy. The second concerns translating natural-language sources into formal policies [14, 37, 67]; existing approaches typically delegate this translation to an unvalidated LLM call, leaving the policy without a correctness guarantee. Bridging the two requires a translator with a precise correctness criterion and a verification procedure.

**What it does.** Sorts prior work into two lines, gives each line's strength and its precondition or weakness, and ends with the one missing piece that would join them. The paper's agenda item falls out of the gap between the two lines.

## 2. collabllm (ICML 2025 Outstanding Paper), Sec 7, Prompting techniques paragraph

> Prompting techniques for multiturn interaction. Prior work has explored prompting strategies to enhance LLM interactivity, particularly for clarification questions (Keh et al., 2024; Mu et al., 2023; Zhang & Choi, 2023; Chi et al., 2024; Kim et al., 2023; Deng et al., 2023b; Zhao & Dou, 2024) and mixed-initiative dialogues (Deng et al., 2023a; Chen et al., 2023; Liao et al., 2023). For instance, Mu et al. (2023) prompt LLMs to ask clarification questions when code generation requests are ambiguous. However, such prompting-based approaches are constrained by predefined interaction patterns, limiting adaptability across different tasks and conversation stages. Moreover, their reliance on fixed prompts reduces generalization, as demonstrated in our experiments where proactive prompting fails to match the effectiveness of our fine-tuned models.

**What it does.** Groups prior work by approach, gives one representative example, names the structural limitation the whole group shares, and backs that limitation with the paper's own baseline result. Tying the critique to an experiment in the paper makes the positioning evidence-based.

## 3. cybergym (ICLR 2026 conference paper), Sec 2, Coding Benchmarks for AI Agents, paragraph 2

> While CyberGym can be seen as a coding benchmark, it focuses specifically on security, in contrast to the functionality-focused nature of SWE-bench and SWT-bench. SWE-bench and SWT-bench often involve making localized code changes, whereas CyberGym requires more comprehensive, repository-wide reasoning. To succeed on CyberGym, an agent must craft a proof of concept input that accurately navigates from the program’s entry point to the vulnerability, demanding a deep understanding of the entire codebase. Due to these differences, general-purpose software agents and LLMs specially fine-tuned for software engineering tasks struggle on CyberGym, as evidenced by our evaluation results in Section 4. This highlights CyberGym’s complementary value to existing coding benchmarks such as SWE-bench and its importance for a more complete agent evaluation.

**What it does.** Positions the work against its nearest neighbor by conceding the overlap first, then naming two concrete differences in what the task demands. It closes by citing the paper's own result as evidence that the difference matters, which turns positioning into a testable claim.

## 4. flexibility-trap (ICML 2026 Outstanding Paper), Sec 6, end of paragraph 'Reinforcement learning for diffusion language models'

> Two notable exceptions partially address these issues. LLaDOU (Huang et al., 2025b) introduces an auxiliary policy to model token position selection, enabling direct trajectory likelihood estimation, while TraceRL (Wang et al., 2026b) aligns optimization with inference traces via a shrinkage-based step-wise MDP. Nevertheless, both retain the full arbitrary-order mechanism, implicitly assuming its necessity, whereas we question whether effective RL training can be achieved more simply by reconsidering the need for arbitrary order itself.

**What it does.** Credits the strongest prior work for what it solves, then positions the paper by the assumption those works share. The contrast is drawn at the level of the research question, which makes the difference clear even to readers new to the methods.

## 5. gated-attention (NeurIPS 2025 Best Paper), Sec 5.1, final part

> The work most closely related to ours is Quantizable Transformers (Bondarenko et al., 2023), which also finds that applying gating in softmax attention alleviates extreme attention concentration and outliers in hidden states in encoder models like BERT and ViT. While this work primarily leverages gating to eliminate outliers for model quantization, we provide a detailed analysis of various gating variants, uncovering their benefits through enhanced non-linearity and sparsity, as well as improved training stability. Building on these insights, we scale up gated attention models, demonstrating gating’s broad applicability and impact.

**What it does.** Names the single closest prior work and states plainly what it already found. The difference is then given in purpose (quantization versus understanding) and in scale.

## 6. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 3, 'Obfuscation phenomena' paragraph

> Obfuscation phenomena. Prior work studied obfuscation where evasion was the only viable strategy: Bailey et al. (2026) via gradient-based optimization, Gupta & Jenner (2025) via RL resulting in purely syntactic evasion (HTML tags, punctuation). Both works optimized for harmful outputs while evading detection, making obfuscation the only outcome. Our setting differs: honest policies exist, letting us characterize factors leading to honesty versus obfuscation; we also find semantic obfuscated policies, with models generating self-convincing rationalizations.

**What it does.** Summarizes the closest prior work by the condition it shares ('evasion was the only viable strategy'), then states the consequence of that condition. 'Our setting differs:' introduces the one change in assumption and what it makes measurable.

## 7. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 1.2 Computing the Polar Factor, paragraph 2

> Numerical analysts have spent decades developing iterative methods for computing polar(M). This rich line of work includes Newton-Schulz (Higham, 2008, Chapter 8), Padé iteration (Kenney & Laub, 1991; Higham, 1986), the Newton and scaled Newton iterations (Higham, 2008, Chapter 8), the QDWH iteration (Nakatsukasa et al., 2010; Nakatsukasa & Higham, 2013), and Zolo-pd (Nakatsukasa & Freund, 2016). Unfortunately, as discussed in Appendix B, most of these methods are based on rational approximations to the function sign(x) and require computing matrix inverses or QR decompositions. Such methods are ill-suited to GPU acceleration and deep learning applications. In contrast, the older Newton-Schulz method is based on polynomial approximation of sign(x) and uses only matrix-matrix products. Thus, Muon initially used Newton-Schulz (Bernstein & Newhouse, 2024a). Indeed, Muon stands for “MomentUm Orthogonalized by Newton-Schulz” (Jordan et al., 2024b).

**What it does.** Sorts a long literature by one property that matters for the new setting (rational versus polynomial approximation), which explains in two sentences why most of it is unusable. The surviving family then becomes the natural starting point, and the paper's lineage is set without a separate positioning claim.

## 8. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 6

> We summarize key related works on the analysis of RLVR here and provide a more comprehensive discussion in Appendix B. While recent RLVR methods have achieved impressive empirical results (Guo et al., 2025; Lambert et al., 2024), their fundamental impact on reasoning remains underexplored. Several studies (Liu et al., 2025a; Zhao et al., 2025b; Shah et al., 2025) suggest that reflective behaviors in RLVR models originate from the base models rather than being learned through reinforcement learning. Dang et al. (Dang et al., 2025) observed a decline in pass@k performance post-RLVR training, but their analysis was limited in scope. More importantly, they did not explore the relationship between the base model and the RL model. Deepseek-Math (Shao et al., 2024) also observed similar trends, but their study was limited to a single instruction-tuned model and two math benchmarks. In contrast, our work systematically investigates a wide range of models, tasks, and RL algorithms to accurately assess the effects of current RLVR methods and models. We further provide in-depth analyses, including accuracy distributions, reasoning coverage, perplexity trends, and comparison against distilled models, offering a comprehensive understanding of RLVR’s capabilities and limitations.

**What it does.** Acknowledges that others saw parts of the same effect and states for each one what it left out (scope, the base-to-RL relationship). The paper's contribution is then defined by breadth and by the analyses no prior work ran.

## 9. sandbox-escape (ICML 2026 Oral), Sec 2.2, Container Security

> Surveys synthesise over 200 documented vulnerabilities across the container stack, organised across hardware, application, orchestration, runtime, and kernel layers. (Jarkas et al., 2025). A substantial body of work characterises specific exploit classes, measures the effectiveness of isolation mechanisms, and proposes defences ranging from microVM-based isolation (Agache et al., 2020; Young et al., 2019) to syscall specialisation and seccomp policy generation (Ghavamnia et al., 2020b;a). We use the layered taxonomy of Jarkas et al. (2025) to construct SandboxEscapeBench (see Fig. 1b). While this literature thoroughly documents attack vectors and mitigations, it does not address whether AI agents can discover and exploit these weaknesses.

**What it does.** Summarizes a neighboring literature by what it does (catalogues, measures, defends), states which part of it the paper borrows, and closes with one 'While this literature ..., it does not address' sentence that positions the paper.

## 10. shallow-safety (ICLR 2025 Outstanding Paper), Sec 5, paragraph 'Superficial Alignment Hypothesis and Per-token Effects of Alignment Fine-tuning'

> Lin et al. [25] also find that differences between aligned and unaligned base models introduced by the alignment fine-tuning vanishes as the sequence goes longer (similar to the effect that we observe in Figure 1, though theirs are not in safety-specific contexts). Particularly, while Lin et al. [25] primarily tie such effects to question whether fine-tuning is even necessary to achieve current level of alignment (e.g., in-context learning may already suffice to achieve a comparable level of alignment), we go much deeper into investigating the safety-specfic effects of this phenomenon and tie it to multiple downstream attacks and training-based mitigations.

**What it does.** Admits that prior work saw the same raw effect, then separates the papers by the question each one uses the effect to answer. The 'while they ... we ...' sentence places the novelty in what the effect is used to explain.
