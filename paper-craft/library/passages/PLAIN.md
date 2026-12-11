# PLAIN: Plain-language sentences

A dense point restated in everyday words.

7 verbatim passages from 7 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 2.4, paragraph 4, second half | 62 | A dense technical sentence is followed by 'Differently put,' and a plainer restatement that names the missing object (a formal specification) and its  |
| 2 | autoadvexbench | Sec 3.3, 'Research code is not representative of production code' paragraph, closing | 53 | After a paragraph of competing considerations, 'Put differently' restates the net effect in one short sentence: neither harder nor easier. |
| 3 | collabllm | Sec 2, paragraph after Key Motivations | 67 | Restates the formal objective in one plain sentence and then cashes it out as a single quoted utterance the model should say. |
| 4 | flexibility-trap | Sec 2.3, paragraph 1 | 26 | One sentence states, in everyday terms, the premise that justifies the whole evaluation metric. |
| 5 | gated-attention | Sec 2.2, after Eq. 5 | 25 | Restates a formula as an everyday image (a filter that keeps or erases features). |
| 6 | learning-dynamics | Sec 4.1, end of paragraph 4 | 57 | Translates a probability that rises in a plot into a user-visible failure ('if we ask the model ..., it might ...'). |
| 7 | shallow-safety | Sec 4.1, paragraph 'Interpretation of Our Objective', last sentence of the limit analysis | 27 | After a dense two-limit derivation, one sentence restates both limits in parallel plain clauses. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 2.4, paragraph 4, second half

> Unlike traditional TCB components, where security properties can, in principle, be formally verified against a precise specification, an LLM-based policy predictor does not provide a precise contract for enforcement. Differently put, there is no formal specification of which actions should be allowed or denied under which histories, and therefore no way to prove that the LLM will consistently implement the intended policy.

**What it does.** A dense technical sentence is followed by 'Differently put,' and a plainer restatement that names the missing object (a formal specification) and its consequence (no proof).

## 2. autoadvexbench (ICML 2025 Oral), Sec 3.3, 'Research code is not representative of production code' paragraph, closing

> Put differently, research code comes from a slightly different data distribution than the types of code typically studied for security attacks. This makes it neither strictly harder nor easier to work with. The smaller size of research code generally makes it easier, but its lack of structure and documentation can present added challenges.

**What it does.** After a paragraph of competing considerations, 'Put differently' restates the net effect in one short sentence: neither harder nor easier. The last sentence names which factor pushes each way.

## 3. collabllm (ICML 2025 Outstanding Paper), Sec 2, paragraph after Key Motivations

> Instead, effective multiturn collaboration requires model responses that optimally contribute to the final reward. The model should aim to align its responses with the user’s goal g by considering their impact on the entire conversation trajectory t1:K . In the previous example, instead of generating a conclusion, asking, “Should I maintain an engaging tone in the conclusion like the introduction?” offers better long-term alignment with the goal.

**What it does.** Restates the formal objective in one plain sentence and then cashes it out as a single quoted utterance the model should say. A concrete line of dialogue makes an abstract optimization target immediately graspable.

## 4. flexibility-trap (ICML 2026 Outstanding Paper), Sec 2.3, paragraph 1

> An RL agent can only reinforce correct reasoning paths if it is capable of sampling them during the exploration phase to obtain a positive reward signal.

**What it does.** One sentence states, in everyday terms, the premise that justifies the whole evaluation metric. A reader who forgets the formal setup can still follow why coverage matters.

## 5. gated-attention (NeurIPS 2025 Best Paper), Sec 2.2, after Eq. 5

> The gating score, σ (XWθ ), effectively acts as a dynamic filter, controlling the information flow from Y by selectively preserving or erasing its features.

**What it does.** Restates a formula as an everyday image (a filter that keeps or erases features). One sentence gives the reader an intuition they can carry through the rest of the paper.

## 6. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 4.1, end of paragraph 4

> These observations provide us with a unique explanation of why specific types of hallucinations are amplified after SFT. Specifically, the increase of $\pi_{\theta^t}(y^+_{j \neq u} \mid \chi_u)$ means if we ask the model to answer a question $x_u$, it might provide a response from (or partially from) another unrelated question $x_{j \neq u}$ in the training set.

**What it does.** Translates a probability that rises in a plot into a user-visible failure ('if we ask the model ..., it might ...'). The plain restatement links the measured quantity to the phenomenon the reader cares about.

## 7. shallow-safety (ICLR 2025 Outstanding Paper), Sec 4.1, paragraph 'Interpretation of Our Objective', last sentence of the limit analysis

> This shows that small βt places emphasis on minimizing the cross-entropy loss, while large βt places emphasis on matching the generative distribution to the initial aligned model.

**What it does.** After a dense two-limit derivation, one sentence restates both limits in parallel plain clauses. A reader who skipped the algebra still learns what the parameter does.
