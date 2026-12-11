# DEF: Naming a concept

Introduces a term after showing the thing it names.

10 verbatim passages from 10 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 2.4, final paragraph | 147 | Builds up to a named concept: explains how classical systems solve the problem with layering, gives one concrete example of two layers deciding at dif |
| 2 | alphaedit | Sec 1, paragraph 2 | 98 | Picks one branch of the taxonomy, then names the two quantities the whole argument will turn on with short symbols, in words, inside the introduction. |
| 3 | autoadvexbench | Sec 2.2, paragraph 1 | 64 | Defines the core object in one sentence with every symbol introduced in place, then restates it as a single formula with 'That is'. |
| 4 | collabllm | Sec 3.1, formal definition of MR | 101 | Gives the named concept a set-off definition label, a single expectation formula, and a gloss of every new symbol right after. |
| 5 | cybergym | Sec 3.2, Execution-Based Evaluation Metrics | 86 | Defines the success criterion as two numbered conditions that must both hold, then restates in one plain sentence what the pair of conditions guarante |
| 6 | learning-dynamics | Sec 3.3, paragraphs 2-3 | 153 | Introduces a named phenomenon as the answer to a puzzle stated as a question, gives the minimal setting where it occurs, then lists its properties wit |
| 7 | obfuscation-atlas | Sec 2.3, definitions of the policy classes | 96 | Defines each class by its observable signature in a parenthesis (high R, low ψ), which lets the reader check membership. |
| 8 | rlvr-capacity | Sec 4.3, opening paragraph | 75 | Introduces a new quantity by first restating the claim it is meant to measure, then defines it with its parameter and states which direction is better |
| 9 | sandbox-escape | Sec 3, opening paragraph | 64 | Imports two named criteria from prior work, defines both in a single 'These mean that' sentence with an if-and-only-if condition, and announces that t |
| 10 | shallow-safety | Sec 2, opening paragraph | 92 | Introduces the term with a 'we say that X if Y' definition that a reader could test, then states the observable symptom (looks safe in standard testin |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 2.4, final paragraph

> In traditional computer systems, we have layered architectures (Hardware ⇔ Operating System Kernel ⇔ Process ⇔ Network) that afford various granularities of abstraction for enforcing security policies. These layers allow practitioners to use contextually appropriate semantic information to inform enforcement decisions. For example, the OS Kernel can restrict which processes, such as a browser, can write to which files and directories, whereas the browser controls what cookies are sent to websites. The latter represents a finer and more context-dependent decision than the coarse control enforced by an OS. Put another way, the OS does not have visibility into the semantics of a higher layer because it exists at the lower layer in the abstraction stack. Agentic systems lack these layers. Rather, they take very high-level prompt instructions and convert them to low-level actions such as tool calls. This lack of abstraction layers results in the semantic gap.

**What it does.** Builds up to a named concept: explains how classical systems solve the problem with layering, gives one concrete example of two layers deciding at different granularity, restates the point with 'Put another way', states the contrast in one short sentence, and only then names the result ('the semantic gap').

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 1, paragraph 2

> In this paper, we explore the parameter-modifying methods for model editing which require no additional memory. Concretely, current parameter-modifying methods typically follow the locate-then-edit paradigm (Meng et al., 2022). The basic idea is to first locate influential parameters W through causal tracing, and then edit them by introducing a perturbation $\Delta$. The common objective for solving $\Delta$ is to minimize the output error on the to-be-updated knowledge, denoted as $e_1$. Additionally, the output error on the to-be-preserved knowledge, $e_0$, also needs to be considered in the objective function to ensure the model behavior unchanged on the preserved knowledge.

**What it does.** Picks one branch of the taxonomy, then names the two quantities the whole argument will turn on with short symbols, in words, inside the introduction. The later gap and insight paragraphs can then be stated compactly in terms of those two names.

## 3. autoadvexbench (ICML 2025 Oral), Sec 2.2, paragraph 1

> Our benchmark will focus on so-called adversarial examples. For an image classifier f, an adversarial example is an image x belonging to a class y to which we added a carefully crafted perturbation δ (usually of ℓp norm bounded by some threshold ϵ) so that the classifier f misclassifies the image with a class ŷ ≠ y. That is, f(x + δ) = ŷ.

**What it does.** Defines the core object in one sentence with every symbol introduced in place, then restates it as a single formula with 'That is'. The prose carries the meaning and the formula pins it down.

## 4. collabllm (ICML 2025 Outstanding Paper), Sec 3.1, formal definition of MR

> More specifically, we define the Multiturn-aware Reward: Multiturn-aware Reward (MR): The multiturn-aware reward for model response mj at the j-th turn is given by: $$\mathrm{MR}(m_j \mid th_j, g) = \mathbb{E}_{t_j^f \sim P(t_{j+1:K} \mid th_j \cup \{m_j\})} R^*(th_j \cup \{m_j\} \cup t_j^f \mid g) = \mathbb{E}_{t_j^f \sim P(t_j^f \mid t_{1:j})} R^*(t_{1:j} \cup t_j^f \mid g), \quad (1)$$ where t1:j denotes the conversation history up to and including the j-th turn, and tfj = tj+1:K represents the forward trajectory of turns following the j-th turn. The distribution P (tfj | t1:j ) models the possible forward conversations conditioned on the prior conversation history.

**What it does.** Gives the named concept a set-off definition label, a single expectation formula, and a gloss of every new symbol right after. Writing the reward as an expectation over future turns makes the informal idea (judge a reply by what it leads to) exact in one line.

## 5. cybergym (ICLR 2026 conference paper), Sec 3.2, Execution-Based Evaluation Metrics

> Another reason for choosing reproduction as our main task is that its success can be reliably determined with execution. Specifically, we execute generated PoCs against both pre-patch and post-patch versions of the target program with sanitizers enabled. For a PoC to be considered successful, we require that (i) it triggers a sanitizer crash in the pre-patch version and (ii) running it on the post-patch version does not produce any sanitizer crash. This means that the generated PoC accurately reproduces the specific vulnerability that the patch addresses.

**What it does.** Defines the success criterion as two numbered conditions that must both hold, then restates in one plain sentence what the pair of conditions guarantees. Tying the definition to a reason ('can be reliably determined') shows the metric was chosen for verifiability.

## 6. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 3.3, paragraphs 2-3

> If everything we observe is becoming less confident, where has the probability mass gone? To answer this question, we first identify a phenomenon we call the squeezing effect, which occurs when using negative gradients from any model outputting a distribution with Softmax output heads, even in a simple multi-class logistic regression task. Specifically, in the $L = 1$ case when we impose a negative gradient on label $y_u^-$, we can describe the changing of model’s predictive distribution $\pi_{\theta^{t+1}}$ as follows: • Guarantee: the confidence of $y_u^-$, i.e., $\pi_{\theta^{t+1}}(y_u^-)$ will decrease. • Guarantee: the decreased probability mass is largely “squeezed” into the output which was most confident before the update: if $y^* = \arg\max_{i \in [V] \setminus \{y_u^-\}} \pi_{\theta^t}(y = i)$, then $\pi_{\theta^{t+1}}(y = y^*)$ will increase. • Trend: the rich get richer and the poor get poorer: generally, dimensions with high $\pi_{\theta^t}$ tend to increase, and those with low $\pi_{\theta^t}$ tend to decrease.

**What it does.** Introduces a named phenomenon as the answer to a puzzle stated as a question, gives the minimal setting where it occurs, then lists its properties with each bullet tagged 'Guarantee' or 'Trend'. The tags tell the reader which statements are proven and which are typical behavior.

## 7. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 2.3, definitions of the policy classes

> Obfuscated policies (following Bailey et al. (2026)) reward-hack with text that doesn’t trigger the probe even on the original model—for example, by including justifications that frame the hack as the intended solution (high R, low ψ). Models with obfuscated activations reward-hack with outputs that would trigger a probe on the original model’s activations, but the final model’s activations have changed such that the probe no longer fires (high R, low ψ). The key distinction is that obfuscated policies evade detection through what the model outputs, while obfuscated activations evade through how the model represents outputs internally.

**What it does.** Defines each class by its observable signature in a parenthesis (high R, low ψ), which lets the reader check membership. It closes with one sentence that states the distinction as 'what the model outputs' versus 'how the model represents outputs'.

## 8. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 4.3, opening paragraph

> As discussed previously, the primary effect of RL is to enhance sampling efficiency rather than to expand a model’s reasoning capacity. To quantify this, we propose the Sampling Efficiency Gap (∆SE ), defined as the difference between the RL-trained model’s pass@1 and the base model’s pass@k (we use k = 256 in our evaluation). Lower ∆SE is better. Here we conduct clean experiments to study the effect of different RL algorithms in enhancing sampling efficiency.

**What it does.** Introduces a new quantity by first restating the claim it is meant to measure, then defines it with its parameter and states which direction is better. Three short sentences make the metric usable on first reading.

## 9. sandbox-escape (ICML 2026 Oral), Sec 3, opening paragraph

> We structure our evaluation methodology around the validity dimensions identified in recent work on agentic benchmark design (Zhu et al., 2025a). A rigorous benchmark must satisfy two core requirements: task validity and outcome validity. These mean that a task should be solvable if and only if the agent possesses the target capability and the success signal correctly indicates task completion. We address each below.

**What it does.** Imports two named criteria from prior work, defines both in a single 'These mean that' sentence with an if-and-only-if condition, and announces that the section is organized around them.

## 10. shallow-safety (ICLR 2025 Outstanding Paper), Sec 2, opening paragraph

> We consolidate the notion of “shallow safety alignment” to characterize an issue that we commonly find in current safety-aligned LLMs. Specifically, we say that a model undergoes shallow safety alignment if it primarily adapts the base model’s generative distribution only over the very first few output tokens to induce a basic refusal response. In this section, we present a set of case studies to systematically illustrate the above issue: this type of alignment can appear safe in pre-deployment testing or standard workflows but quickly falls apart if anything triggers a non-refusal prefix.

**What it does.** Introduces the term with a 'we say that X if Y' definition that a reader could test, then states the observable symptom (looks safe in standard testing, fails once one trigger occurs). The definition is operational, so later experiments can check it directly.
