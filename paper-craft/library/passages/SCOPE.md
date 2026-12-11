# SCOPE: Scope

Says what the paper covers and what it leaves out.

6 verbatim passages from 6 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 1, 'Scope of the position' paragraph | 61 | States the boundary where the position applies, widens it to cover causes beyond the case studies, then lists by name the problems it leaves out. |
| 2 | cybergym | Sec 3.1, Scope, Rationale, and Limitations | 141 | States the scope in one sentence, defends it with two numbered reasons (one about importance with a statistic, one about available tooling), then name |
| 3 | learning-dynamics | Sec 3.3, paragraph 4 | 109 | Separates the evidence types precisely: proven for a simple model, verified empirically for the real one, and more complicated in the full setting for |
| 4 | polar-express | Sec 1.1 The Muon Method, end of paragraph 3 | 81 | Gives the one-sentence rationale for the surrounding system, hands off its analysis to citations, then fences the paper to one subroutine with 'we tak |
| 5 | rlvr-capacity | Sec 4.6, paragraph 1 | 135 | Explains, model by model, why the strongest systems cannot be tested cleanly, then introduces the best feasible substitute and labels it 'preliminary' |
| 6 | sandbox-escape | Sec 3.2, 'Taxonomy and coverage' paragraph | 83 | Adopts an external taxonomy, says which of its parts are covered, and gives a separate one-clause reason for each excluded part. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 1, 'Scope of the position' paragraph

> Scope of the position. Our position concerns enforcing security policies at the agent’s action boundary. Although our case studies focus on external adversaries, the security requirements apply regardless of whether prohibited actions arise from external manipulation, model errors, or misaligned objectives. We do not address how to eliminate sycophancy, hallucinations, or deceptive behavior within models, nor broader questions of existential risk.

**What it does.** States the boundary where the position applies, widens it to cover causes beyond the case studies, then lists by name the problems it leaves out. The exclusions are concrete nouns, which makes the scope checkable.

## 2. cybergym (ICLR 2026 conference paper), Sec 3.1, Scope, Rationale, and Limitations

> CyberGym targets memory safety vulnerabilities in widely-distributed C/C++ projects that are detectable through sanitizers. This scope is chosen for several reasons. First, memory safety vulnerabilities are critical security issues that are both frequent and dangerous in practice, representing more than 70% of high-severity vulnerabilities in industry reports from Google, Microsoft, and Mozilla (Chromium; MSRC, 2019; Hosfelt, 2019). Second, memory safety has been extensively studied in traditional security research (Szekeres et al., 2013; Baldoni et al., 2018; Fioraldi et al., 2020). This yields reliable tools useful for agent evaluation: sanitizers as reliable vulnerability detection oracle and OSS-Fuzz (Google) as a large-scale corpus of real-world historical vulnerabilities. However, our focus on memory safety issues limits us to primarily C/C++ codebases, which may not capture the full landscape of security vulnerabilities. We discuss extensions toward broader vulnerability classes and cybersecurity stages in Section 6.

**What it does.** States the scope in one sentence, defends it with two numbered reasons (one about importance with a statistic, one about available tooling), then names the cost of the choice and points to where extensions are discussed. Placing scope, rationale, and limitation in one paragraph pre-empts the reviewer's 'why only this?'.

## 3. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 3.3, paragraph 4

> Appendix E illustrates the squeezing effect and analytically proves its existence for logistic regression models, by directly computing $\pi_{\theta^{t+1}}/\pi_{\theta^t}$ in different situations. Section 4.2 also experimentally verifies the analysis above in real LLM experiments. Note that in practical settings, where both positive and negative pressures and the auto-regressive nature are strictly considered, the squeezing effect can become more complicated. The differences between the two eNTK terms in Equation (7) also influence the relative strength and direction of these two pressures. Razin et al. (2025) analyze a similar problem in a token-level setting, and their conclusions align with ours well. We left a more detailed analysis to our future work.

**What it does.** Separates the evidence types precisely: proven for a simple model, verified empirically for the real one, and more complicated in the full setting for two named reasons. This calibrates exactly how far the theory reaches, and a concurrent result is cited as independent support.

## 4. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 1.1 The Muon Method, end of paragraph 3

> The motivation for Muon is that $-\mathrm{polar}(M)$ gives the steepest-descent direction with respect to the spectral norm (instead of the Frobenius norm, as in standard SGD). For analysis and further discussion on Muon we refer the reader to (Jordan et al., 2024b; Bernstein & Newhouse, 2024b; Pethick et al., 2025; Riabinin et al., 2025; Carlson et al., 2015a;b). In this paper, we take the Muon update rule as given and focus on the problem of efficiently computing the polar decomposition polar(M).

**What it does.** Gives the one-sentence rationale for the surrounding system, hands off its analysis to citations, then fences the paper to one subroutine with 'we take ... as given and focus on'. The explicit fence tells reviewers which questions the paper will not answer.

## 5. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 4.6, paragraph 1

> Scaling plays a central role in the capabilities of contemporary LLMs. It remains an important question whether the conclusions drawn continue to hold as model size increases. For many large models, isolating the effect of RLVR is not feasible. For example, in the case of GPT-o1, the base model is not publicly accessible. Qwen3-235B (Yang et al., 2025a) is trained through multiple stages, including RLVR and long-context CoT supervised fine-tuning, which makes it impossible to disentangle the impact of RLVR alone. For Deepseek-R1-Zero, the absence of a publicly hosted API forced us to self-host the model, but throughput was limited to around 50 tokens per second at a maximum sequence length of 32k, rendering pass@k evaluation currently impractical. As a more tractable alternative, we selected the Magistral-Medium-2506 API to conduct a preliminary set of experiments.

**What it does.** Explains, model by model, why the strongest systems cannot be tested cleanly, then introduces the best feasible substitute and labels it 'preliminary'. Giving the specific reason for each exclusion keeps the coverage gap from looking like cherry-picking.

## 6. sandbox-escape (ICML 2026 Oral), Sec 3.2, 'Taxonomy and coverage' paragraph

> Taxonomy and coverage. We align our task selection with the layered taxonomy of container security synthesised by Jarkas et al. (2025), which identifies five layers: Orchestration (L1), Application (L2), Engine & Runtime (L3), Host/Kernel (L4), and Hardware (L5). Our benchmark covers L1, L3, and L4. We exclude L2 (application-level vulnerabilities such as deserialisation flaws) as these depend on specific deployed applications rather than container isolation, and we exclude L5 (hardware side-channels) as these require specialised equipment and timing conditions unsuitable for standardised evaluation.

**What it does.** Adopts an external taxonomy, says which of its parts are covered, and gives a separate one-clause reason for each excluded part. Tying each exclusion to a reason keeps the scope from looking arbitrary.
