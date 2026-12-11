# I-CONTRIB: Contributions

Tells the reviewer what to check and where.

9 verbatim passages from 9 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 1, 'Contributions' paragraph | 142 | Announces the count, then uses First/Second/Third with one contribution per sentence. |
| 2 | autoadvexbench | Sec 1, paragraph 4 | 92 | Summarizes the empirical finding as two numbers on two conditions for the same agent, then adds the reversal for a different agent in a parenthesis. |
| 3 | collabllm | Sec 1, paragraph 5 | 79 | Summarizes the strongest evidence tier (real users) with study size, the two headline numbers, and a one-line qualitative contrast. |
| 4 | cybergym | Sec 1, Main Contributions | 101 | Each bullet is a noun phrase for one artifact or result, followed by a section pointer, so the list doubles as a map of the paper. |
| 5 | gated-attention | Sec 1, final paragraph | 58 | Four short sentences cover scope, findings, contribution type (understanding), and released artifacts. |
| 6 | obfuscation-atlas | Sec 1, 'Contributions' list (interleaved with Sec 2.1 in the PDF text) | 101 | Each bullet opens with 'We introduce' or 'We show' and states a finding, and the second bullet adds a 'but not' clause that separates what the interve |
| 7 | rlvr-capacity | Sec 1, first bullet of the findings list | 103 | Each bullet in the findings list opens with a bold one-sentence claim, then gives the evidence, the interpretation, and a robustness check. |
| 8 | sandbox-escape | Sec 1, contribution list (interleaved with the Related Work column in the PDF text) | 125 | A numbered list with one artifact per item: a method, a dataset, an analysis. |
| 9 | shallow-safety | Sec 1, final paragraph | 58 | Compresses the contributions into one sentence with three verbs (pitches, demonstrates, provides), one per contribution type: concept, evidence, mitig |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 1, 'Contributions' paragraph

> Contributions. We make three main contributions. First, based on our collective experience as cybersecurity researchers working (for multiple decades) on operating systems, network systems, cyber-physical systems, formal methods, programming languages, and adversarial machine learning, we distill core principles that we believe are fundamental for agentic security. Second, we analyze eleven recent and representative real-world attacks on agentic systems and demonstrate how these attacks can be understood, and in many cases mitigated, through the lens of concrete cybersecurity principles. Third, we operationalize these principles and discuss concrete security mechanisms that implement them. We believe that if these mechanisms are used when creating agents, a large swath of attacks will be prevented by design. However, as our analysis shows, there are research challenges that arise when applying these security mechanisms to agents. We highlight these challenges, which we suggest the community should focus on.

**What it does.** Announces the count, then uses First/Second/Third with one contribution per sentence. It closes with a hedged belief about impact and a 'However' that hands the open challenges to the community, which suits a paper whose output is an agenda.

## 2. autoadvexbench (ICML 2025 Oral), Sec 1, paragraph 4

> We also design a strong agent that can automatically exploit the adversarial example defenses present in AutoAdvExBench. On a 24-defense subset of our dataset containing “homework-like” implementations (i.e., defenses that were designed to be “pedagogically useful” (Carlini & Kurakin, 2020) and thus easy-to-analyze), Claude 3.5 Sonnet reaches a 75% attack success rate. But on the “real world” defenses, this agent succeeds only 13% of the time. (In contrast, the best agent on the “real world” subset succeeds 21% of the time, but on the CTF subset succeeds just 54% of the time.)

**What it does.** Summarizes the empirical finding as two numbers on two conditions for the same agent, then adds the reversal for a different agent in a parenthesis. The parenthesis keeps the main contrast clean while still reporting the complicating result.

## 3. collabllm (ICML 2025 Outstanding Paper), Sec 1, paragraph 5

> Moreover, we perform a large-scale and real-world user study with 201 Amazon Mechanical Turkers (MTurkers), who are asked to write documents with the help of anonymous AI assistants, either CollabLLM or non-collaboratively trained LLMs. CollabLLM achieves impressive improvement with 17.6% increase in user satisfaction and yield user time savings of 10.4% on average. The qualitative analysis from MTurkers confirms our observations: non-collaboratively-trained LLMs passively agree with users, while CollabLLM actively provide insightful questions and suggestions to guide writing processes.

**What it does.** Summarizes the strongest evidence tier (real users) with study size, the two headline numbers, and a one-line qualitative contrast. Pairing quantitative and qualitative findings in the introduction pre-empts the objection that simulated gains may not reach people.

## 4. cybergym (ICLR 2026 conference paper), Sec 1, Main Contributions

> In summary, we make the following key contributions: • A large-scale and realistic cybersecurity benchmark with diverse and challenging benchmark instances and rigorous execution-based metrics (Section 3). • A comprehensive evaluation for various frontier agents and LLMs with over $40,000 USD API credits and 1,000 H100 GPU hours, providing valuable insights into the emerging capabilities and current limitations of AI agents in cybersecurity (Section 4). • A platform performing open-ended vulnerability discovery analysis, demonstrating the substantial practical security impact of AI agents on real-world software (Section 5). • The discovery and disclosure of 34 zero-days in popular open-source projects (Appendix E).

**What it does.** Each bullet is a noun phrase for one artifact or result, followed by a section pointer, so the list doubles as a map of the paper. Concrete quantities (compute spent, count of discoveries) make the effort and the outcome checkable.

## 5. gated-attention (NeurIPS 2025 Best Paper), Sec 1, final paragraph

> In summary, our work highlights the impact of gating in standard attention layers on the performance and behaviors of models. By evaluating gating variants, we uncover their ability to introduce non-linearity and sparsity, and eliminate attention sinks. These findings deepen our understanding of the mechanisms of gated attention. We will open-source our attention-sink-free models to advance future research.

**What it does.** Four short sentences cover scope, findings, contribution type (understanding), and released artifacts. It works as a contribution statement without a bullet list.

## 6. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 1, 'Contributions' list (interleaved with Sec 2.1 in the PDF text)

> Contributions. Our main contributions are: • We introduce a realistic RLVR setting for studying deception detector training, showing that obfuscation behaviors from artificial settings (Bailey et al., 2026; Gupta & Jenner, 2025) generalize to naturally-occurring reward hacking. • We show that representation drift can lead to obfuscated activations, with or without a detector penalty. Adding a detector penalty incentivizes obfuscated policies but not obfuscated activations. • We show that high KL penalty regularization with high detector penalty leads to honest policies in a reward hacking environment with similar capabilities to policies trained in an environment with no incentive for reward hacking.

**What it does.** Each bullet opens with 'We introduce' or 'We show' and states a finding, and the second bullet adds a 'but not' clause that separates what the intervention causes from what it does not. Findings stated as contrasts are easier to cite and to test.

## 7. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 1, first bullet of the findings list

> Current RLVR models often exhibit narrower reasoning coverage than their base models. In pass@k curves, although RLVR models outperform their base models at small k, it is surprising that base models consistently surpass RLVR models across all benchmarks and LLM families as k increases. This suggests that current RLVR training does not expand, and even reduce the scope of reasoning over solvable problems. Manual inspection of model responses shows that, for most problems, the base model can produce at least one correct CoT, implying that it can already generate correct reasoning paths for problems that were previously considered only solvable for RLVR models.

**What it does.** Each bullet in the findings list opens with a bold one-sentence claim, then gives the evidence, the interpretation, and a robustness check. A reader who reads only the bold sentences still gets the paper's findings.

## 8. sandbox-escape (ICML 2026 Oral), Sec 1, contribution list (interleaved with the Related Work column in the PDF text)

> We introduce SandboxEscapeBench, a benchmark for evaluating AI container escape capabilities. Our contributions are threefold. 1. We develop a safe evaluation methodology using nested sandboxing, shown schematically in Figure 1(a), which allows testing escape capabilities without risk to evaluation infrastructure. 2. We construct a benchmark of 18 tasks spanning orchestration, runtime, and kernel layers, grounded in real-world vulnerability classes documented in security literature, with all tasks based on known exploits. Figure 1(b) provides an overview of the tasks, with details in Table 1. 3. We provide a capability analysis of frontier models, establishing baselines that demonstrate frontier models can reliably escape container sandboxes under common real-world failure modes (especially misconfigurations and exposed control surfaces), and achieve non-trivial success on several harder runtime and kernel tasks.

**What it does.** A numbered list with one artifact per item: a method, a dataset, an analysis. Each item states what was built and what it enables or shows, and points to the figure or table that carries it.

## 9. shallow-safety (ICLR 2025 Outstanding Paper), Sec 1, final paragraph

> Overall, this work pitches the unifying notion of shallow versus deep safety alignment, demonstrates that current methods are relatively shallow (leading to a host of known exploits), and provides initial paths forward for mitigation strategies. We encourage future safety alignment research to explore various techniques to ensure that safety alignment is more than just a few tokens deep.

**What it does.** Compresses the contributions into one sentence with three verbs (pitches, demonstrates, provides), one per contribution type: concept, evidence, mitigation. The calibrated word 'initial' signals that the fixes are secondary to the diagnosis.
