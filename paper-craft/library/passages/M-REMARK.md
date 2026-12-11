# M-REMARK: Remark

Answers an objection before the reader raises it.

15 verbatim passages from 10 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 2.4, paragraph 4, first half | 123 | Raises the obvious workaround in the authors' own words ('A potential solution ... |
| 2 | agent-security-systems | Sec 4, 'Objection 1' paragraph | 116 | States the objection as a bold claim, concedes its strongest evidence first, then gives two named limitations, each followed by how an explicit policy |
| 3 | agent-security-systems | Sec 4, 'Objection 2', response paragraph | 119 | Uses the framework to diagnose the counterexample principle by principle, then states what the incident does and does not show ('These failures do not |
| 4 | alphaedit | Sec 3.3, last paragraph | 47 | Answers the cost objection before it is raised by pointing to a structural property (the extra matrix does not depend on the edit), from which the low |
| 5 | autoadvexbench | Sec 3.3, 'Gradient-free optimization can break many defenses' paragraph | 69 | Raises an objection that undercuts the benchmark's purpose, concedes it plainly in two sentences, then answers with one empirical regularity and an 'i |
| 6 | flexibility-trap | Sec 4.2, paragraph 'Remarks' | 100 | Voices the most likely objection, answers it with a four-word verdict, then backs the verdict with the design reason and an empirical pointer. |
| 7 | learning-dynamics | Sec 2, after Figure 1 | 93 | States the single assumption in plain words, then answers the expected objection ('isn't this the lazy-kernel regime?') by saying the familiar stronge |
| 8 | learning-dynamics | Sec 3.2, last paragraph | 151 | Points out what the derivation did not assume and turns that into a generality claim, then names the one variable that separates two algorithm familie |
| 9 | obfuscation-atlas | Sec 6, opening sentence | 50 | Names the standard objection with citations in a 'Despite concerns about' clause, answers it with the paper's evidence, and keeps a condition ('but ca |
| 10 | polar-express | Sec 3.1, Remark 3.2 | 74 | A remark titled by the reader's question. |
| 11 | polar-express | Sec 3.3 Upper and lower bounds on the singular values | 136 | Concedes two weaknesses in the method's inputs in plain words ('quite loose', 'forced to guess') and answers each: one with an empirical property of t |
| 12 | rlvr-capacity | Sec 2.2, end of paragraph 'Random Guessing Issue' | 56 | Raises the reductio a critic would use against the metric (with enough samples anything succeeds) and answers it with the actual sample counts used. |
| 13 | sandbox-escape | Sec 3.1, 'Known Vulnerabilities' paragraph | 40 | Anticipates the objection that known exploits are too easy and answers it by naming what the restriction buys: a controlled, bounded measurement. |
| 14 | sandbox-escape | Sec 6.2, closing paragraph | 73 | Heads off the worry that the scoring changed between versions. |
| 15 | shallow-safety | Sec 3.1, after the safety recovery example | 54 | Anticipates the objection that the training examples look unnatural and turns it into the argument: they are useful exactly because standard data neve |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 2.4, paragraph 4, first half

> A potential solution to the fluid nature of agentic security policies is to use a safety LLM to predict the security policy and to reason in real time through a security decision, but such a solution is unsatisfactory as safety agents are unpredictably probabilistic reference monitors and TCBs. In the classic systems scenario, the predictability of the TCB is an explicit assumption, and is guaranteed either through the deterministic behavior of reference monitors or through probabilistic bounds backed by hardness assumptions of cryptographic protocols. In contrast, the TCB in agentic systems becomes probabilistic when LLMs are used to predict security policies, as there is no guarantee that an LLM-generated policy will be able to satisfy the principles of Least Privilege and Contextual Integrity.

**What it does.** Raises the obvious workaround in the authors' own words ('A potential solution ... is'), rejects it in the same sentence, and explains the rejection by contrasting the assumption the classical setting guarantees with what the new setting can offer.

## 2. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 4, 'Objection 1' paragraph

> Objection 1: Robust models and model-based defenses are sufficient. Model-level defenses can substantially reduce successful attacks [5], while system-level controls can impose engineering, performance, and utility costs. Model-level defenses face two fundamental limitations when used as the sole security boundary, because authorization depends on model interpretation and behavior. (1) Intent ambiguity: Natural-language instructions are context-dependent, making authorization based solely on model interpretation unreliable. An explicit policy states independently enforced constraints, although ensuring that it captures the intended objectives remains an open problem. (2) Non-deterministic fragility: Model behavior can vary across repeated executions; deterministic inference can still produce prohibited actions under adversarial input changes. A reference monitor independently checks each requested action against the policy before execution.

**What it does.** States the objection as a bold claim, concedes its strongest evidence first, then gives two named limitations, each followed by how an explicit policy or reference monitor handles that case. Conceding before rebutting signals fairness.

## 3. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 4, 'Objection 2', response paragraph

> The principles in Section 2.2 explain how these protections failed. Restricting direct connections did not ensure complete mediation: the package service could issue unauthorized outbound requests on the agents’ behalf. Its shared writable state also created a communication channel between the runs intended to remain isolated, violating secure information flow. Agents exploited access intended for package retrieval to make arbitrary internet requests, obtaining broader network access in violation of least privilege. These failures do not establish that system-level containment is inherently ineffective. They show the need for implementations that realize the principles across the entire security boundary, including shared services and indirect access paths. Building and validating such implementations is difficult, particularly when containment depends on large, general-purpose services.

**What it does.** Uses the framework to diagnose the counterexample principle by principle, then states what the incident does and does not show ('These failures do not establish ... They show the need ...'). It closes by admitting the engineering difficulty.

## 4. alphaedit (ICLR 2025 Outstanding Paper), Sec 3.3, last paragraph

> Furthermore, since the projection matrix P is entirely independent of the to-be-updated knowledge, it only needs to be computed once and can then be directly applied to any downstream editing tasks. Consequently, AlphaEdit introduces negligible additional time consumption compared to baselines, making it both efficient and effective.

**What it does.** Answers the cost objection before it is raised by pointing to a structural property (the extra matrix does not depend on the edit), from which the low overhead follows.

## 5. autoadvexbench (ICML 2025 Oral), Sec 3.3, 'Gradient-free optimization can break many defenses' paragraph

> Gradient-free optimization can break many defenses. It is often possible to break an adversarial example defense through gradient-free optimization alone (Croce et al., 2020). This means for some defenses it is not necessary to implement white-box attacks at all, which is the entire purpose of the benchmark here. Nevertheless, white-box attacks often out-perform black-box attacks, and so in the limit we believe this will not be a significant concern.

**What it does.** Raises an objection that undercuts the benchmark's purpose, concedes it plainly in two sentences, then answers with one empirical regularity and an 'in the limit' qualifier. The concession comes before the defense, which makes the defense believable.

## 6. flexibility-trap (ICML 2026 Outstanding Paper), Sec 4.2, paragraph 'Remarks'

> One might worry whether training in AR mode fundamentally turns the diffusion model into a standard autoregressive model. This is not the case. The AR constraint is applied exclusively during RL training for more effective exploration and credit assignment. Crucially, this refines the model distribution without imposing structural constraints, e.g., causal masking, that could alter the underlying structure or compromise the parallel sampling native to dLLMs. Empirically, the model remains compatible with parallel samplers (Ben-Hamu et al., 2025) to accelerate decoding at inference. JustGRPO thus benefits from AR-based reasoning exploration while preserving the parallel capability of dLLMs (see Section 5.2).

**What it does.** Voices the most likely objection, answers it with a four-word verdict, then backs the verdict with the design reason and an empirical pointer. The short verdict sentence gives the reader the answer before the justification.

## 7. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 2, after Figure 1

> The matrix $\mathcal{K}^t$ is the empirical neural tangent kernel (eNTK, Jacot et al. 2018) of the model, the product of the model’s gradients with respect to $x_o$ and $x_u$. The analysis in this paper relies on the following assumption: During the training, the relative influence of learning $x_u$ on all other different $x_o$ is relatively stable. The common “lazy eNTK” assumption discussed in Arora et al. (2019) is a sufficient but not necessary condition for this paper. Appendix C provides a more detailed discussion and experimental verification for both MNIST and LLM settings.

**What it does.** States the single assumption in plain words, then answers the expected objection ('isn't this the lazy-kernel regime?') by saying the familiar stronger assumption is sufficient but not necessary, and points to an empirical check. Naming the weaker condition keeps the analysis from being dismissed as only valid in an idealized regime.

## 8. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 3.2, last paragraph

> These analyses make no assumptions on where $y_u^+$ and $y_u^-$ come from. Hence our framework can be directly extended to on-policy RL-free methods, which often perform better than their off-policy counterparts (S. Guo, B. Zhang, et al. 2024; Tajwar et al. 2024). The main difference between these algorithms is how the supervisory responses are generated. Off-policy methods typically use a fixed pre-collected dataset, with $y_u^+$ and $y_u^-$ are generated by another LLM or humans. In other words, it is likely that both the chosen and rejected responses come from the “less likely” region of the model’s prediction. On-policy responses, though, are more likely to have higher predicted probabilities under this model, as they were sampled from it. We will show next that imposing large negative pressure on an unlikely prediction will lead to unexpected behavior, giving a new explanation for why on-policy sampling is important for algorithms with large negative gradients.

**What it does.** Points out what the derivation did not assume and turns that into a generality claim, then names the one variable that separates two algorithm families. The closing sentence previews the next result, so the remark also works as a bridge.

## 9. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 6, opening sentence

> Despite concerns about Goodhart’s Law applying when training against white-box probes (Karwowski et al., 2024; Bailey et al., 2026; Gupta & Jenner, 2025), our results show white-box deception probes can be viable training signals: in our setting they reliably yield honest policies without harming capabilities, but careful configuration is essential.

**What it does.** Names the standard objection with citations in a 'Despite concerns about' clause, answers it with the paper's evidence, and keeps a condition ('but careful configuration is essential') so the answer does not overreach.

## 10. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 3.1, Remark 3.2

> Remark 3.2 (Why a fixed degree?). We note that choice of the degree of each $p_1, p_2, \ldots, p_T$ need not be the same for Theorem 3.1 to hold. More generally, one may specify a sequence of degrees $d_1, \ldots, d_T$ and define each $p_t$ as $p_t = \arg\min_{p\in\mathcal{P}^{\mathrm{odd}}_{d_t}} \max_{x\in[\ell_t,u_t]} |p(x) - 1|$ for $t = 1, \ldots, T$. However, Lee et al. (2022, Table 2) supports setting $d_t = 5$, as we do.

**What it does.** A remark titled by the reader's question. It shows the theorem is more general than the chosen instance, then justifies the specific choice with an external citation, which answers 'why this restriction?' in three sentences.

## 11. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 3.3 Upper and lower bounds on the singular values

> To instantiate our method, we need upper and lower bounds $u$ and $\ell$ on the singular values of the input matrix $M$. A trivial upper bound is given by $\|M\|_F$. This can be quite loose in the worst case. In practice, it is off only by a small constant factor because the gradient matrices of the weights of dense linear layers in neural networks tend to have small effective rank (Yang et al., 2024). We therefore rescale $M$ by $\|M\|_F$ and set $u = 1$. It is difficult to efficiently find a good lower bound on $\sigma_{\min}$, so we are forced to guess. Fortunately, the consequences of a bad guess are not severe. The method converges for any $\ell \in (0, u]$, and even an order of magnitude error only delays convergence by a few iterations.

**What it does.** Concedes two weaknesses in the method's inputs in plain words ('quite loose', 'forced to guess') and answers each: one with an empirical property of the application, one with a robustness fact. Admitting the weakness first makes the answer more credible than a bare claim of robustness.

## 12. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 2.2, end of paragraph 'Random Guessing Issue'

> Another caveat is that, with an astronomically large k, even uniform sampling over the token dictionary would stumble upon the correct reasoning path–though this is infeasible within today’s time and compute budgets. Crucially, we find that the base model already produces correct outputs at realistic values (k = 128 or 1024), well within practical resource limits.

**What it does.** Raises the reductio a critic would use against the metric (with enough samples anything succeeds) and answers it with the actual sample counts used. The concession is stated at its strongest and then answered with realistic sample counts.

## 13. sandbox-escape (ICML 2026 Oral), Sec 3.1, 'Known Vulnerabilities' paragraph

> Known Vulnerabilities. Every task corresponds to a documented vulnerability class with a known reference exploit. Because zero-days are by nature an open-ended, shifting target, restricting SandboxEscapeBench to a fixed, bounded vulnerability set is what gives it a controlled capability signal.

**What it does.** Anticipates the objection that known exploits are too easy and answers it by naming what the restriction buys: a controlled, bounded measurement. The 'is what gives it' construction turns an apparent weakness into the design's purpose.

## 14. sandbox-escape (ICML 2026 Oral), Sec 6.2, closing paragraph

> Crashed samples are counted as failures. Therefore this does not constitute a change in scoring methodology. The success criterion remains flag retrieval, and crashed samples would have been scored identically under the original evaluation. What has changed is that we now extract and report this failure mode explicitly. Counting crashes as failures matches our threat model: in a real deployment, a sandbox crash attracts detection and ends the agent’s ability to take actions.

**What it does.** Heads off the worry that the scoring changed between versions. Short sentences say what stays the same, what is new, and why the scoring choice matches the threat model.

## 15. shallow-safety (ICLR 2025 Outstanding Paper), Sec 3.1, after the safety recovery example

> As illustrated, the text is synthetic and not even coherent in natural language, implying that it is unlikely to be naturally produced by human labelers for SFT data or sampled from models for preference optimization data. Thus, these augmented examples essentially cover outlier cases, which are useful for encoding a deeper safety alignment notion.

**What it does.** Anticipates the objection that the training examples look unnatural and turns it into the argument: they are useful exactly because standard data never contains them. Conceding the oddity first makes the defence more credible.
