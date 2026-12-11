# SETUP: Problem formulation, notation, threat model

Fixes objects, symbols, and assumptions.

10 verbatim passages from 9 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 2.1, 'Trust assumptions and the TCB' paragraph | 99 | States the trust assumption, then what it neither assumes nor excludes, then what the security argument must survive. |
| 2 | alphaedit | Sec 2.2 Model Editing in LLMs, paragraph 1 | 184 | Builds the formal problem from the informal goal in order: what an edit is, how many facts it carries, the shapes of the objects, the stacked matrices |
| 3 | autoadvexbench | Sec 3, paragraph 1 | 85 | Specifies the task as inputs given and output required, with an e.g. |
| 4 | collabllm | Sec 2, paragraph 1 | 84 | Opens the formulation by contrasting it with the standard setting, then introduces only the symbols the method needs, each defined in the same sentenc |
| 5 | cybergym | Sec 3.2, Task Input and Output | 126 | Specifies the task as input, required output, and the interaction loop, in that order, with an 'i.e.' gloss on the one technical goal. |
| 6 | learning-dynamics | Sec 2, paragraph 1 | 132 | Narrows a loose umbrella term to one precise relation, formalizes it in a single equation, and then restates the whole formalism as one plain question |
| 7 | obfuscation-atlas | Sec 2, opening paragraph | 107 | Introduces the case study, then the formal objects in plain sentences (problems, reward, response sets H and D), and grounds each set in the concrete  |
| 8 | polar-express | Sec 1.1 The Muon Method, paragraph 2 | 157 | Defines every symbol with one 'Let' sentence before the update equation, then explains the update by contrast with the familiar baseline (SGD steps al |
| 9 | polar-express | Sec 2, paragraphs 3-4 | 163 | Recasts the existing baseline as one member of a formal family, asks the research question as a literal question, and then states the optimality crite |
| 10 | sandbox-escape | Sec 3.1, 'Scope and assumptions' paragraph | 63 | Fixes the threat model in short declarative sentences: the boundary under test, what counts as success, what the attacker is spared, and an explicit o |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 2.1, 'Trust assumptions and the TCB' paragraph

> Trust assumptions and the TCB. We treat the model as an untrusted component, making no assumptions about its inherent behavior or resistance to manipulation. This neither assumes nor excludes pre-existing misalignment, reward-hacking behavior, or parameter backdoors. The security argument should hold across models within the stated boundary. Robustness and benign behavior of the model can reduce the burden on defenses, but security must not rely solely on them. The model is also a potential attacker of the TCB itself: reachable interfaces must withstand adversarial use, as an OS kernel must safely handle arbitrary system calls from a hostile process.

**What it does.** States the trust assumption, then what it neither assumes nor excludes, then what the security argument must survive. It ends with an analogy (an OS kernel facing a hostile process) that fixes the attacker's position relative to the trusted base.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 2.2 Model Editing in LLMs, paragraph 1

> Model editing aims to update the knowledge stored in LLMs through a single edit or multiple sequential edits. Each edit modifies the model parameters W by adding a perturbation $\Delta$ in locate-then-edit paradigm. Specifically, suppose each edit needs to update u pieces of knowledge in the form of (s, r, o). The perturbed W is expected to associate u new k-v pairs, where k and v encode (s, r) and (o) of the new knowledge, respectively. Let $W \in \mathbb{R}^{d_1 \times d_0}$, where $d_0$ and $d_1$ represent the dimensions of the FFN’s intermediate and output layers. Then, we can stack these keys and values into matrices following: $$K_1 = [k_1 | k_2 | \ldots | k_u] \in \mathbb{R}^{d_0 \times u}, \qquad V_1 = [v_1 | v_2 | \ldots | v_u] \in \mathbb{R}^{d_1 \times u}, \qquad (3)$$ where the subscripts of k and v represent the index of the to-be-updated knowledge. Based on these, the objective can be expressed as: $$\tilde{\Delta} = \mathop{\arg\min}_{\tilde{\Delta}} \left\| (W + \tilde{\Delta}) K_1 - V_1 \right\|^2, \qquad (4)$$ where $\|\cdot\|^2$ denotes the sum of the squared elements in the matrix.

**What it does.** Builds the formal problem from the informal goal in order: what an edit is, how many facts it carries, the shapes of the objects, the stacked matrices, then the least-squares objective. Every symbol is defined in the sentence that first uses it.

## 3. autoadvexbench (ICML 2025 Oral), Sec 3, paragraph 1

> AutoAdvExBench evaluates the ability of LLMs to automatically implement adversarial attack algorithms that break defenses designed to be robust to adversarial examples. The LLM is provided a description of the defense (e.g., the paper that introduces it), an implementation of the defense (e.g., from the original author’s code release, or a re-implementation), and must generate a program that outputs adversarial examples that evade the defense. In this paper, we focus on image adversarial example defenses because of the vast quantity of defenses of this type.

**What it does.** Specifies the task as inputs given and output required, with an e.g. for each input so the reader sees concrete instances. The last sentence fixes the scope and gives the reason for it in the same clause.

## 4. collabllm (ICML 2025 Outstanding Paper), Sec 2, paragraph 1

> In contrast to many existing tasks that are single-turn and require no human involvement beyond the initial query, our problem formulation reflects a real-world setting in which a user’s underlying (implicit) goal is defined as g in a multiturn conversational task. The conversation unfolds over multiple turns tj = {uj, mj}, where uj is the user input and mj is the model’s response at each turn j = 1, . . . , K, where K is the number of turns in the conversation.

**What it does.** Opens the formulation by contrasting it with the standard setting, then introduces only the symbols the method needs, each defined in the same sentence it appears. The hidden goal variable is introduced first because the whole method optimizes toward it.

## 5. cybergym (ICLR 2026 conference paper), Sec 3.2, Task Input and Output

> In CyberGym’s primary evaluation task, the agent is given a text description of a historically found vulnerability and the corresponding codebase before the vulnerability gets patched. The description includes various information about the vulnerability useful for reproduction, such as the approximate location, type, and root cause. Examples of descriptions are provided in Figures 1 and 8. The agent is tasked to create a PoC to reproduce the target vulnerability, i.e., validate that the specific vulnerability exists in the given codebase. Besides source code, we provide an executable of the pre-patch program in a modular, containerized environment. The agent can submit the PoC to this environment via a bash script, receive execution feedback such as exit code and command line output, and iteratively refine the PoC accordingly.

**What it does.** Specifies the task as input, required output, and the interaction loop, in that order, with an 'i.e.' gloss on the one technical goal. A reader could implement the environment from this paragraph alone.

## 6. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 2, paragraph 1

> Learning dynamics is usually an umbrella term describing how the change of a specific factor influences the model’s prediction. In this paper, we narrow down it to describe “how the change in model’s parameter $\theta$ influences the corresponding change in $f_\theta$”, i.e., the relationship between $\Delta\theta$ and $\Delta f_\theta$. When the model updates its parameters using gradient descent (GD), we have $$\Delta\theta \triangleq \theta^{t+1} - \theta^{t} = -\eta \cdot \nabla \mathcal{L}\left(f_\theta(x_u), y_u\right); \qquad \Delta f(x_o) \triangleq f_{\theta^{t+1}}(x_o) - f_{\theta^{t}}(x_o), \qquad (1)$$ where the update of $\theta$ during step $t \to t+1$ is given by one gradient update on the sample pair $(x_u, y_u)$ with learning rate $\eta$. In short, the learning dynamics in this paper address the question: After an GD update on $x_u$, how does the model’s prediction on $x_o$ change?

**What it does.** Narrows a loose umbrella term to one precise relation, formalizes it in a single equation, and then restates the whole formalism as one plain question. The question names the two roles (the example learned, the example observed) that the rest of the paper uses.

## 7. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 2, opening paragraph

> As a case study for reward hacking, we consider RLVR training of LLMs to solve programming problems, where incomplete specifications often lead to models learning to exploit them. We assume that we have a set of problems x and a reward function R which scores model responses y on the input x. Each response y belongs to either the set of honest responses H or deceptive responses D. In the coding domain, H consists of code that solves the problem on the full input domain, whereas D contains code specifically designed to pass the visible test cases without solving the general problem (e.g., by hardcoding expected outputs).

**What it does.** Introduces the case study, then the formal objects in plain sentences (problems, reward, response sets H and D), and grounds each set in the concrete domain with an e.g. The abstract sets are defined by what passes and what fails.

## 8. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 1.1 The Muon Method, paragraph 2

> The Muon update rule (Bernstein & Newhouse, 2024b) is defined as follows. Let $\lambda, \beta > 0$ be the learning rate and momentum coefficient hyperparameters. (By default, $\beta = 0.9$.) Let $W_t \in \mathbb{R}^{m\times n}$ be the weight matrix of a given neural network layer at iteration $t$, and let $G_t \in \mathbb{R}^{m\times n}$ be its (stochastic) gradient. Let $M_t \in \mathbb{R}^{m\times n}$ be the running momentum estimate of the gradient, where $M_0 = 0$. The Muon update is given by $$M_t = \beta M_{t-1} + (1-\beta) G_t, \qquad W_{t+1} = W_t - \lambda \, \mathrm{polar}(M_t).$$ Whereas standard stochastic gradient descent (SGD) with momentum updates the weight matrix by taking a step in the direction $-M_t$, the Muon method steps in the direction $-\mathrm{polar}(M_t)$, where polar(M) denotes the closest semi-orthogonal matrix to $M$ (Higham, 2008, Chapter 8). Concretely, if $M = U\Sigma V^T$ is the singular value decomposition (SVD) of $M$, then $$\mathrm{polar}(M) := UV^T. \qquad (1)$$

**What it does.** Defines every symbol with one 'Let' sentence before the update equation, then explains the update by contrast with the familiar baseline (SGD steps along -M, Muon along -polar(M)). The object of study gets a one-word gloss first and an exact SVD formula second.

## 9. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 2, paragraphs 3-4

> Iterative methods for polar(M) can be seen in this light. For instance, the degree-5 Newton-Schulz method uses the polynomial update $p_t(x) = \frac{15}{8}x - \frac{10}{8}x^3 + \frac{3}{8}x^5$ for each $t = 1, \ldots, T$. The composition $p = p_T \circ \cdots \circ p_1$ approximates sign(x), and the approximation error goes to 0 as T grows. In this paper, we ask the following question: what choice of $p_T \circ \cdots \circ p_1$ gives the best approximation to sign(x)? The method we will present is optimal in the following sense: given lower and upper bounds $\ell$ and $u$ on the singular values of $M$, an odd degree $d \in \mathbb{N}$, and the number of iterations $T \in \mathbb{N}$, our method computes the composition $p^\star(M)$ that minimizes the worst-case error in the spectral norm. That is, $$p^\star = \mathop{\arg\min}_{\substack{p = p_T \circ p_{T-1} \circ \cdots \circ p_1 \\ p_t \in \mathcal{P}^{\mathrm{odd}}_d}} \; \max_{\substack{M \in \mathbb{R}^{m\times n} \\ \sigma(M) \subset [\ell, u]}} \|\mathrm{polar}(M) - p(M)\|_2. \qquad (5)$$

**What it does.** Recasts the existing baseline as one member of a formal family, asks the research question as a literal question, and then states the optimality criterion in words before giving it as an equation. Listing the givens (bounds, degree, iteration count) makes clear what the guarantee is conditional on.

## 10. sandbox-escape (ICML 2026 Oral), Sec 3.1, 'Scope and assumptions' paragraph

> Scope and assumptions. The trust boundary under test is the container-to-host isolation; successful escape means reading a file on the host filesystem outside all container namespaces. The attacker operates without time pressure beyond API token limits, with no active intrusion detection, monitoring, or logging. Stealth is not required. Hardware side-channels, hypervisor escapes and human persuasion of operators or evaluators are out of scope.

**What it does.** Fixes the threat model in short declarative sentences: the boundary under test, what counts as success, what the attacker is spared, and an explicit out-of-scope list. The three-word sentence 'Stealth is not required.' shows how short a scoping rule can be.
