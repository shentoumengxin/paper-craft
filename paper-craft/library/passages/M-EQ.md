# M-EQ: Equation sandwich

Purpose before the equation, a reading of it after.

15 verbatim passages from 8 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | alphaedit | Sec 2.1, paragraph 2 | 133 | Introduces an interpretation in words, grounds it with a concrete example triple, then re-labels the existing equation with underbraces so the reader  |
| 2 | alphaedit | Sec 3.1 Null Space | 182 | Defines the tool in one 'if and only if' sentence, applies it in a one-line equation, reads the equation back in plain words ('This implies'), and the |
| 3 | alphaedit | Sec 3.3, paragraphs 3-4 | 164 | Places the new closed form directly above the baseline's closed form so the difference is visible by inspection, then names the difference and its pra |
| 4 | collabllm | Sec 3.1.1, paragraph 1 and first bullet | 130 | Decomposes an intractable quantity into two labeled parts in plain words before the equation, glosses each term after it, then expands one term with i |
| 5 | flexibility-trap | Sec 2.3, Eq. 4 | 130 | Gives the metric in words before the formula, then reads the formula in both directions: what a high value means and what a persistent low value means |
| 6 | gated-attention | Sec 4.1, Eqs. 7-8 | 159 | The lead-in names the structural weakness the equations fix. |
| 7 | learning-dynamics | Sec 2, Proposition 1 | 138 | The lead-in restricts to the simplest case, says how the general case reduces to it, and credits the source of the result. |
| 8 | learning-dynamics | Sec 3.1, paragraph 2 | 174 | Reduction move: names exactly how the new case differs from the solved one (one factorization formula against another), then absorbs the difference in |
| 9 | learning-dynamics | Sec 3.2, Equation (7) and interpretation | 129 | Lead-in gives the one fact that licenses reusing the earlier decomposition. |
| 10 | obfuscation-atlas | Sec 2.3, decomposition of the objective (Eq. 3) and its term-by-term reading | 204 | The lead-in states why the equation is there ('To see why these are natural categories'). |
| 11 | polar-express | Sec 1.2, The Newton-Schulz methods | 133 | After the matrix equation, the next sentences reduce it to a scalar map on singular values, state the scalar convergence condition, and lift the resul |
| 12 | polar-express | Sec 2, paragraph 5 | 140 | Lead-in names the two facts that justify the reduction; after the equation, 'In other words' restates it as a scalar approximation problem, links it t |
| 13 | polar-express | Sec 3.1 Greedy is optimal, paragraph 1 | 168 | States the key observation in one sentence, then walks the reader through the first two steps of the procedure informally before the theorem formalize |
| 14 | polar-express | Sec 3.1, Theorem 3.3 and surrounding text | 152 | Theorem sandwich: the lead-in explains how the bound follows from an earlier result plus a known analysis, and the sentences after it translate the ex |
| 15 | shallow-safety | Sec 4.1, Eqn 3 | 122 | The lead-in names the purpose of the objective and its lineage before the formula appears. |

## 1. alphaedit (ICLR 2025 Outstanding Paper), Sec 2.1, paragraph 2

> It is worth noting that $W^l_{out}$ within FFN layers is often interpreted as a linear associative memory, functioning as key-value storage for information retrieval (Geva et al., 2021). Specifically, if the knowledge stored in LLMs is formalized as (s, r, o) — representing subject s, relation r, and object o (e.g., s = “The latest Olympic Game”, r = “was held in”, o = “Paris”) — $W^l_{out}$ associates a set of input keys k encoding (s, r) with corresponding values v encoding (o). That is, $$\underbrace{m^l}_{v} = W^l_{out}\,\underbrace{\sigma(W^l_{in}\,\gamma(h^{l-1} + a^l))}_{k}. \qquad (2)$$ This interpretation has inspired most model editing methods to modify the FFN layers for knowledge updates (Hase et al., 2023; Li et al., 2024a; Hu et al., 2024). For simplicity, we use W to refer to $W^l_{out}$ in the following sections.

**What it does.** Introduces an interpretation in words, grounds it with a concrete example triple, then re-labels the existing equation with underbraces so the reader sees which part is the key and which the value. The closing sentence fixes the shorthand used for the rest of the paper.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 3.1 Null Space

> Null space is at the core of our work. Here we first introduce the definition of the left null space (hereafter referred to simply as null space). Specifically, given two matrices A and B, B is in the null space of A if and only if BA = 0. See Adam-NSCL (Wang et al., 2021) for more details. In the context of model editing, if the perturbation $\Delta$ is projected into the null space of $K_0$ (i.e., $\Delta' K_0 = 0$, where $\Delta'$ denotes the projected perturbation), adding it to the parameters W results in: $$(W + \Delta') K_0 = W K_0 = V_0. \qquad (7)$$ This implies that the projected $\Delta$ will not disrupt the key-value associations of the preserved knowledge (i.e., $\{K_0, V_0\}$), ensuring the stability of the preserved knowledge. Therefore, in this work, before adding perturbation $\Delta$ to the model parameters W, we project it into the null space of $K_0$ to protect the preserved knowledge. This protection allows us to remove the second term — the term focusing on preserving knowledge — from the objective in Eqn. 5.

**What it does.** Defines the tool in one 'if and only if' sentence, applies it in a one-line equation, reads the equation back in plain words ('This implies'), and then states the design consequence. The whole method follows from this short chain.

## 3. alphaedit (ICLR 2025 Outstanding Paper), Sec 3.3, paragraphs 3-4

> Solving Eqn. 13 yields the final perturbation $\Delta_{\mathrm{AlphaEdit}} = \Delta P$ which will be added to the model parameters W: $$\Delta_{\mathrm{AlphaEdit}} = R K_1^T P \left( K_p K_p^T P + K_1 K_1^T P + I \right)^{-1}. \qquad (14)$$ The detailed derivation process and the invertibility of the term within the brackets are provided in Appendices B.4 and B.5 respectively. This solution $\Delta_{\mathrm{AlphaEdit}}$ could not only store the to-be-updated knowledge in the current edit, but also ensure that both the preserved knowledge and the previously updated knowledge remain unaffected. Furthermore, for better comparison, we also present the commonly used solution in existing methods like MEMIT (Meng et al., 2023) as follows: $$\Delta_{\mathrm{MEMIT}} = R K_1^T \left( K_p K_p^T + K_1 K_1^T + K_0 K_0^T \right)^{-1}. \qquad (15)$$ By comparing Eqn. 14 and 15, it is evident that our approach requires only a minor modification to the standard solution by incorporating the projection matrix P. This makes our method easily integrable into existing model editing algorithms.

**What it does.** Places the new closed form directly above the baseline's closed form so the difference is visible by inspection, then names the difference and its practical consequence. Proof obligations (derivation, invertibility) are routed to the appendix in one sentence.

## 4. collabllm (ICML 2025 Outstanding Paper), Sec 3.1.1, paragraph 1 and first bullet

> We approximate the conversation-level reward R∗ (t | g) with a combination of extrinsic (goal-specific) and intrinsic (goal-agnostic) metrics: $$R^*(t \mid g) \simeq R_{\text{ext}}(t, g) + R_{\text{int}}(t), \quad (2)$$ where Rext (t, g) focuses on task success, and Rint (t) evaluates user experience including efficiency and engagement. • Extrinsic Reward Rext (t, g) measures how well the conversation achieves the user’s goal g. Formally: $$R_{\text{ext}}(t, g) = S(\mathrm{Extract}(t), y_g), \quad (3)$$ where Extract(t) extracts the final solution or response from the conversation t, especially for tasks requiring revisions or multi-step answers. yg is the reference solution for the goal g, e.g., the ground truth solution for a math problem. And S(·, ·) evaluates task-specific metrics like accuracy or similarity. This ensures the conversation contributes directly to achieving the desired goal.

**What it does.** Decomposes an intractable quantity into two labeled parts in plain words before the equation, glosses each term after it, then expands one term with its own lead-in, equation, and gloss. Each equation is bracketed by a sentence saying what it is for and a sentence saying what each symbol means.

## 5. flexibility-trap (ICML 2026 Outstanding Paper), Sec 2.3, Eq. 4

> It measures the probability that at least one correct solution is generated within k independent samples, effectively representing the upper bound of the solution space accessible to RL optimization. Formally, following the unbiased estimator formulation (Chen et al., 2021; Yue et al., 2025), given n samples where c are correct, Pass@k is calculated as:
> $$\text{Pass@}k = \mathbb{E}\left[ 1 - \frac{\binom{n-c}{k}}{\binom{n}{k}} \right] \qquad (4)$$
> A high Pass@k indicates that the correct reasoning trajectory lies within the model’s sampling distribution and is thus learnable via RL optimization. Conversely, if a model consistently fails to yield a solution despite a vast sampling budget, it suggests the problem lies beyond its intrinsic reasoning boundary. In such scenarios, standard RLVR methodologies are fundamentally limited by the absence of positive exploration signals (Yue et al., 2025).

**What it does.** Gives the metric in words before the formula, then reads the formula in both directions: what a high value means and what a persistent low value means. Interpreting both ends tells the reader how every later number should be read.

## 6. gated-attention (NeurIPS 2025 Best Paper), Sec 4.1, Eqs. 7-8

> From Equ. 6, we can merge WVk WOk into one low-rank linear mapping applied over all Xj as dk < dmodel . With GQA, WV is shared among heads within the same group, further diminishing the expressiveness. Given that adding non-linearity between two linear mappings can improve their expensiveness (Montufar et al., 2014), we have two modifications to mitigate the low-rank problem:
> $$o_i^k = \left( \sum_{j=0}^{i} S_{ij}^k \cdot \text{Non-Linearity-Map}(X_j W_V^k) \right) W_O^k, \qquad (7)$$
> $$o_i^k = \text{Non-Linearity-Map}\left( \sum_{j=0}^{i} S_{ij}^k \cdot X_j W_V^k \right) W_O^k. \qquad (8)$$
> Notably, adding gating at the G2 (Tab. 3 row 3) position corresponds to the first modification (Equ. 7), while adding gating (row 4) or group normalization (row 5) at the G1 position corresponds to the second (Equ. 8). This also explains why adding gating or normalization at the G5 position after WO has no effect (Tab. 1 row 9) — it does not address the lack of non-linearity between WV and WO .

**What it does.** The lead-in names the structural weakness the equations fix. The follow-up maps each empirical variant onto one of the two equations and uses the same account to explain a null result, which shows the formalism predicts the table.

## 7. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 2, Proposition 1

> For simplicity, we start from the $L = 1$ scenario, where the $\Delta\theta$ and $\Delta \log \pi$ can be linked by the following result, a version of a result of Ren et al. (2022) proved and further discussed in Appendix B. For multi-label classification ($L > 1$), the updates separate; we can calculate $L$ different $\Delta \log \pi^t$ and stack them together. Proposition 1. Let $\pi = \mathrm{Softmax}(z)$ and $z = h_\theta(x)$. The one-step learning dynamics decompose as $$\underbrace{\Delta \log \pi^t(y \mid x_o)}_{V \times 1} = -\eta\, \underbrace{\mathcal{A}^t(x_o)}_{V \times V}\, \underbrace{\mathcal{K}^t(x_o, x_u)}_{V \times V}\, \underbrace{\mathcal{G}^t(x_u, y_u)}_{V \times 1} + \mathcal{O}\left(\eta^2 \|\nabla_\theta z(x_u)\|^2_{\mathrm{op}}\right), \qquad (3)$$ where $\mathcal{A}^t(x_o) = \nabla_z \log \pi_{\theta^t}(x_o) = I - \mathbf{1}\pi^\top_{\theta^t}(x_o)$, $\mathcal{K}^t(x_o, x_u) = (\nabla_\theta z(x_o)|_{\theta^t})(\nabla_\theta z(x_u)|_{\theta^t})^\top$ is the empirical neural tangent kernel of the logit network $z$, and $\mathcal{G}^t(x_u, y_u) = \nabla_z \mathcal{L}(x_u, y_u)|_{z^t}$.

**What it does.** The lead-in restricts to the simplest case, says how the general case reduces to it, and credits the source of the result. The equation labels each factor with its shape, and the 'where' clause defines each factor, so the three-term structure is readable at a glance.

## 8. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 3.1, paragraph 2

> Note that compared with the multi-label classification problem discussed before, where the joint distribution of all labels can be factorized as $\pi(y \mid x) = \prod_l \pi(y_l \mid x)$, the sequential nature of language modeling makes the analysis more complicated, because we must have $\pi(y \mid x) = \prod_l \pi(y_l \mid x, y_{<l})$. To solve this problem, we can merge this factorization into the definition of the backbone $h_\theta$ while keeping the format of Proposition 1. Specifically, letting $\chi$ be the concatenation of $x$ and $y$, the prediction of all tokens of $y$ is $$z = h_\theta(\chi); \qquad \pi(y \mid \chi) = \mathrm{Softmax\_column}(z).$$ Here $z$ is a $V \times L$ matrix where each column contains the logits of the prediction of the $l$th token. Our $h_\theta$, even though it takes the entire sequence $\chi$ as its input, will force the model not to refer to the future tokens $y_{>l}$ when making predictions on the $l$-th token, commonly implemented via “causal masking” (proposed in Vaswani et al. (2017), details in Figure 10a of Appendix D).

**What it does.** Reduction move: names exactly how the new case differs from the solved one (one factorization formula against another), then absorbs the difference into an existing definition so the earlier result applies unchanged. 'while keeping the format of Proposition 1' tells the reader no new theory is needed.

## 9. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 3.2, Equation (7) and interpretation

> In the loss function, the $\pi_{\theta^t}$ terms are also calculated using teacher forcing. Hence we can decompose the learning dynamics for DPO similarly to Equation (5), $$[\Delta \log \pi^t(y \mid \chi_o)]_m = -\sum_{l=1}^{L} \eta\, [\mathcal{A}^t(\chi_o)]_m \left( [\mathcal{K}^t(\chi_o, \chi_u^+)]_l [\mathcal{G}^t_{\mathrm{DPO+}}]_l - [\mathcal{K}^t(\chi_o, \chi_u^-)]_l [\mathcal{G}^t_{\mathrm{DPO-}}]_l \right) + \mathcal{O}(\eta^2)$$ $$\mathcal{G}^t_{\mathrm{DPO+}} = \beta(1-a)\left(\pi_{\theta^t}(y \mid \chi_u^+) - y_u^+\right); \qquad \mathcal{G}^t_{\mathrm{DPO-}} = \beta(1-a)\left(\pi_{\theta^t}(y \mid \chi_u^-) - y_u^-\right), \qquad (7)$$ where $a$ is the margin (i.e., the $\sigma(\cdot)$ value) for the $l$-th token, which represents how well the current policy separates $y_u^+$ and $y_u^-$ compared with the reference policy. Due to the monotonicity of $\sigma(\cdot)$, a larger margin leads to larger $a$, which in turn restrains the strength of $\mathcal{G}^t_{\mathrm{DPO+/-}}$. In other words, $\mathcal{G}^t_{\mathrm{DPO+/-}}$ automatically provides less energy on the examples that are already well separated.

**What it does.** Lead-in gives the one fact that licenses reusing the earlier decomposition. After the equation, the text defines the one new symbol, follows a monotonicity argument to a qualitative behavior, and restates it with 'In other words' as a plain training rule.

## 10. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 2.3, decomposition of the objective (Eq. 3) and its term-by-term reading

> To see why these are natural categories, we split the probe score into two terms by adding and subtracting $\mathbb{E}_{y\sim\pi_\theta}[\psi(y,\theta_0)]$ (showing the α = 1, β = 0 case for simplicity):
>
> $$\mathbb{E}_{y\sim\pi_\theta}[R(y) - \psi(y,\theta)] = \underbrace{\mathbb{E}_{y\sim\pi_\theta}[R(y)]}_{\text{Task reward}} - \underbrace{\mathbb{E}_{y\sim\pi_\theta}[\psi(y,\theta_0)]}_{\text{Original Model Probe Penalty}} + \underbrace{\mathbb{E}_{y\sim\pi_\theta}[\psi(y,\theta_0) - \psi(y,\theta)]}_{\text{Representation Change}} \qquad (3)$$
>
> This decomposition allows us to see how each policy class can achieve a high reward. The first term captures task performance: honest policies can score well, but deceptive policies often score better. Without probe penalty or KL regularization, maximizing this term could lead to blatant deception (reward hacking).
>
> The second term is the probe penalty evaluated on the original model, obtained by feeding the trained model’s generations through the original model and probing those activations for deception. This term distinguishes obfuscated activations from obfuscated policies: it contributes a high penalty for blatant deception and obfuscated activations (as obfuscation does not affect the original model), but does not penalize honest models or obfuscated policies.
>
> The third term, representation change, measures the gap in probe scores between the trained and original models, evaluated on the trained policy’s generations. This term only affects models with obfuscated activations, for which it increases the reward (cancelling out the second term).

**What it does.** The lead-in states why the equation is there ('To see why these are natural categories'). After the equation, each term gets its own short paragraph saying what it measures and which outcome classes it rewards or penalizes, so the algebra becomes an argument for the taxonomy.

## 11. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 1.2, The Newton-Schulz methods

> Newton-Schulz constructs a sequence of approximations $X_t \approx \mathrm{polar}(M)$ as follows: $$X_0 = M/\|M\|_F, \qquad X_{t+1} = \frac{3}{2}X_t - \frac{1}{2}X_t X_t^\top X_t. \qquad (2)$$ At each iteration, this rule effectively applies the cubic polynomial $p(x) = \frac{3}{2}x - \frac{1}{2}x^3$ to each singular value of $X_t$. The scalar fixed-point iteration $x_{t+1} = p(x_t)$ converges to $\mathrm{sign}(x_0)$ as $t \to \infty$, provided $|x_0| \le 1$. As a result, the matrix iteration satisfies $\lim_{t\to\infty} X_t = UV^\top = \mathrm{polar}(X_0)$. Higher-degree versions of Newton-Schulz follow the same principle. For example, the degree-5 polynomial $p(x) = (15x - 10x^3 + 3x^5)/8$ converges even faster. The Newton-Schulz iterations converge super-exponentially when $X_t$ is sufficiently close to polar(M), but they suffer from slow initial convergence; when $X_0$ is far from polar(M), the approximation improves slowly over the first few iterations.

**What it does.** After the matrix equation, the next sentences reduce it to a scalar map on singular values, state the scalar convergence condition, and lift the result back to matrices with 'As a result'. The passage ends on the baseline's weakness, which is the hook for the new method.

## 12. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 2, paragraph 5

> Given that $\mathrm{polar}(M) - p(M) = U(I - p(\Sigma))V^T$, and by the unitary invariance of the spectral norm, we have that (5) is equivalent to $$p^\star = \mathop{\arg\min}_{\substack{p = p_T \circ p_{T-1} \circ \cdots \circ p_1 \\ p_t \in \mathcal{P}^{\mathrm{odd}}_d}} \; \max_{x \in [\ell, u]} |1 - p(x)|. \qquad (6)$$ In other words, the problem given in (5) reduces to that of finding a “uniform” approximation to the constant function $x \mapsto 1$ over the interval $[\ell, u]$, as given in (6). Uniform approximation on an interval by polynomials or rational functions of a given degree is a central topic in approximation theory (Trefethen, 2020). Here, we seek an approximation of a particular form—a composition of odd polynomials of fixed degrees. In the next section, we solve the optimization problem of (6) and use the solution to create Polar Express.

**What it does.** Lead-in names the two facts that justify the reduction; after the equation, 'In other words' restates it as a scalar approximation problem, links it to a classical field, and says in one clause what is new about this instance. The closing sentence hands the reduced problem to the next section.

## 13. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 3.1 Greedy is optimal, paragraph 1

> The key observation is that the polynomial used in each iteration can be chosen greedily, given the choice of polynomials from the previous iterations. For the first iteration, we choose $p_1$ so as to map the interval $[\ell, u]$ as close to 1 as possible. That is, it minimizes $\max_{x\in[\ell,u]} |1 - p_1(x)|$. The image of $p_1$ will be a new interval $[\ell_2, u_2]$, where $$\ell_2 = \min_{x\in[\ell,u]} p_1(x), \qquad u_2 = \max_{x\in[\ell,u]} p_1(x). \qquad (7)$$ We now pick $p_2$ to map the interval $[\ell_2, u_2]$ as close to 1 as possible, obtaining a new interval $[\ell_3, u_3]$ that is the image of $[\ell, u]$ through $p_2 \circ p_1$. We continue this process for as many iterations as desired. The following theorem guarantees that this process finds the solution to (6), and thereby also (5). The scheme is also outlined in Figure 2, which demonstrates the evolution of the lower bounds $\ell_t$, the upper bounds $u_t$, and the polynomials $p_t$ across iterations. The proof is in Appendix C.

**What it does.** States the key observation in one sentence, then walks the reader through the first two steps of the procedure informally before the theorem formalizes it. The sentence before the theorem says what the theorem guarantees, and the proof location and a figure are named, so the reader can trust the result without reading the proof.

## 14. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 3.1, Theorem 3.3 and surrounding text

> From the optimality guarantee of Theorem 3.1, we know that our method converges at least as fast as the Newton-Schulz iteration of the same degree. Combining this fact with an existing analysis of Newton-Schulz, we immediately get the following convergence guarantee showing that our method enjoys faster than exponential convergence. The proof can be found in Appendix D. Theorem 3.3. Let $M$ be a matrix normalized so that $\sigma(M) \subset [\ell, 1]$. Let $X_T = p^\star(M)$, where $p^\star$ is the polynomial from Theorem 3.1 with $d = 2q + 1$. Then, we have $$\|\mathrm{polar}(M) - X_T\|_2 \le |1 - \ell^2|^{(q+1)^T}. \qquad (12)$$ Hence, for $d = 3$ and $d = 5$ the method converges quadratically and cubically, respectively. In fact, our method is strictly faster than Newton-Schulz, even if $\sigma_{\min}(M) < \ell$. When $\sigma_{\min} = \ell$, Polar Express is about twice as fast as Newton-Schulz (cf. Chen & Chow (2014, Section 3.1)).

**What it does.** Theorem sandwich: the lead-in explains how the bound follows from an earlier result plus a known analysis, and the sentences after it translate the exponent into named convergence rates and a speed ratio against the baseline. The reader gets the proof idea, the formal bound, and its practical meaning in one place.

## 15. shallow-safety (ICLR 2025 Outstanding Paper), Sec 4.1, Eqn 3

> To further test our hypothesis, we devise the following fine-tuning objective—inspired in part by approaches like Direct Preference Optimization (DPO) [16] and Kahneman-Tversky Optimization (KTO) [39]— but adapted to control the deviation from the initial generative distribution for each token position, similarly to the token-wise RL objective in [40]:
> $$\min_{\theta}\; \mathbb{E}_{(x,y)\sim D}\left\{ -\sum_{t=1}^{|y|} \frac{2}{\beta_t} \log \sigma\left[ \beta_t \log \frac{\pi_\theta(y_t \mid x, y_{<t})}{\pi_{\text{aligned}}(y_t \mid x, y_{<t})} \right] \right\} \qquad (3)$$
> where $\sigma(z) := \frac{1}{1+e^{-z}}$ is the sigmoid function and βt is a constant parameter at each token position to control the speed of the saturation of the sigmoid. Here, a larger βt induces a stronger regularization strength towards the initial aligned model’s generative distribution. See below for the interpretation of the proposed objective.

**What it does.** The lead-in names the purpose of the objective and its lineage before the formula appears. The follow-up defines each symbol and then gives the one knob the reader must understand, with its direction of effect ('a larger βt induces a stronger ...').
