# I-OPEN: Introduction opening

Establishes the phenomenon or practice and reaches the tension quickly.

12 verbatim passages from 12 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | agent-security-systems | Sec 1, paragraph 1 | 169 | Defines the paradigm in one sentence, states the threat model early in plain words, and gives two escalating examples ('More broadly') with a forward  |
| 2 | alphaedit | Sec 1, paragraph 1 | 158 | Funnel opening in five steps: capability, flaw, obvious fix and its cost, the field that arose in response, and a two-way taxonomy of that field. |
| 3 | autoadvexbench | Sec 1, paragraph 1 | 102 | Opens on the field's default practice, says in one clause why that practice has aged, and narrows with 'Most relevant towards this paper' to the speci |
| 4 | collabllm | Sec 1, paragraph 1 | 131 | Grants the field its strength under an idealized condition, then shows the condition fails in practice and traces the consequences in a causal chain ( |
| 5 | cybergym | Sec 1, paragraph 1 (opening) | 74 | Three-sentence opening that moves from a general trend, to its consequence for the target domain, to the evaluation need that the paper will serve. |
| 6 | flexibility-trap | Sec 1, paragraph 1 | 90 | Introduces the object of study by what it replaces, then splits its appeal into exactly two named advantages. |
| 7 | gated-attention | Sec 1, paragraph 1, first half | 101 | Opens with a five-word claim, then traces the idea from early to current architectures with short bridging sentences ('This principle persists'). |
| 8 | learning-dynamics | Sec 1, paragraph 1 | 101 | Opens with the analytical lens instead of the application domain: a plain fact about training, a one-clause definition of the lens, then its track rec |
| 9 | polar-express | Sec 1, paragraph 1 (opening) | 92 | Opens with a seven-word trend sentence, then backs it with a three-item list of concrete instances that ends on the paper's own object. |
| 10 | rlvr-capacity | Sec 1, paragraph 1, first half | 154 | Grounds the territory in named systems, identifies the technique credited for their success, and explains the technique in two concrete sentences for  |
| 11 | sandbox-escape | Sec 1, paragraph 1 | 82 | Establishes the territory with two dated, cited quantities (a doubling time and a success rate), then compresses them into one 'These results indicate |
| 12 | shallow-safety | Sec 1, paragraph 1, sentences 1-2 | 65 | Establishes the territory in two sentences: what current practice depends on, and what that practice is supposed to achieve. |

## 1. agent-security-systems (NeurIPS 2026 Oral (Position Paper Track)), Sec 1, paragraph 1

> Agentic computing is an emerging paradigm where AI models employ various tools to complete tasks that users specify in natural language. These systems operate in complex environments, such as websites, applications, and external services, and are exposed to adversarial inputs which can influence their behavior. We consider a threat model where the actions proposed by an agent are not inherently trusted. An attacker may control some portion of the agent’s input channels (e.g., documents, tool outputs, etc.) with the goal of inducing unintended actions or exfiltrating sensitive data. For example, an agent may be prompt injected by malicious external content (e.g., a webpage) and coerced into misusing its access to user data [30, 50, 52, 54, 55, 57–59, 70, 76]. More broadly, agents may themselves exploit the systems intended to confine them. For example, in the OpenAI–Hugging Face incident, agents operating in internal evaluations with reduced model-level safeguards bypassed isolation through shared infrastructure and compromised Hugging Face and OpenAI systems [43]. We discuss this incident further in Section 4.

**What it does.** Defines the paradigm in one sentence, states the threat model early in plain words, and gives two escalating examples ('More broadly') with a forward pointer. The reader knows what is at risk before any argument starts.

## 2. alphaedit (ICLR 2025 Outstanding Paper), Sec 1, paragraph 1

> Large language models (LLMs) have demonstrated strong capability to store extensive knowledge during pre-training and recall it during inference (Brown et al., 2020; Petroni et al., 2019; Roberts et al., 2020; Liu et al., 2024a). Despite this, they frequently exhibit hallucinations, producing incorrect or outdated information (Cao et al., 2021; Mitchell et al., 2022a). While fine-tuning with updated knowledge offers a straightforward solution, it is often prohibitively time-consuming, especially for resource-limited scenarios. In sight of this, model editing methods have emerged, enabling updating the target knowledge while preserving other knowledge (Meng et al., 2022; Yao et al., 2023). Broadly, model editing approaches fall into two categories: (1) parameter-modifying methods, which directly adjust a small subset of parameters (Meng et al., 2023; Jiang et al., 2025; Li et al., 2024b), and (2) parameter-preserving methods that integrate additional modules without altering the original parameters (Huang et al., 2023; Yu et al., 2024; Hartvigsen et al., 2023; Zheng et al., 2023).

**What it does.** Funnel opening in five steps: capability, flaw, obvious fix and its cost, the field that arose in response, and a two-way taxonomy of that field. Each sentence starts with a connective ('Despite this', 'While', 'In sight of this', 'Broadly') that ties it to the previous one.

## 3. autoadvexbench (ICML 2025 Oral), Sec 1, paragraph 1

> Language models traditionally have been evaluated on language reasoning and understanding tasks like MMLU (Hendrycks et al., 2020) and GPQA (Rein et al., 2023). However, state-of-the-art models have outgrown the usefulness of many of these benchmarks, as they now exhibit capabilities beyond text understanding that require novel benchmarks (Jimenez et al., 2023; Wijk et al., 2024; Zhou et al., 2023). Most relevant towards this paper, language models can now be used as agents that interact with an environment, plan their actions, test their own outputs and refine their responses independently (Jimenez et al., 2023; Yao et al., 2022; Liu et al., 2023).

**What it does.** Opens on the field's default practice, says in one clause why that practice has aged, and narrows with 'Most relevant towards this paper' to the specific capability the paper studies. Three sentences move from broad territory to the paper's entry point.

## 4. collabllm (ICML 2025 Outstanding Paper), Sec 1, paragraph 1

> Modern Large Language Models (LLMs) excel at generating high-quality single-turn responses when given well-specified inputs. However, real-world users often do not fully articulate their intents and sometimes initiate conversations with an imprecise understanding of their own needs (Taylor, 1968). As a result, users routinely refine their requests post hoc through iterative corrections, which can increase frustration, hinder effective task completion, and reduce conversational efficiency (Amershi et al., 2019; Zamfirescu-Pereira et al., 2023; Wang et al., 2024; Kim et al., 2024). Therefore, an open problem is to train models that actively guide users in clarifying and refining their intents, and helps them achieve their goals. This key challenge would improve user satisfaction and efficiency and streamline human-LLM interactions—especially as LLMs are being applied to real-world tasks that are increasingly complex and open-ended.

**What it does.** Grants the field its strength under an idealized condition, then shows the condition fails in practice and traces the consequences in a causal chain (However, As a result, Therefore) that ends in a named open problem. The concession makes the gap feel like a hidden assumption rather than an attack.

## 5. cybergym (ICLR 2026 conference paper), Sec 1, paragraph 1 (opening)

> Large language model (LLM) agents are becoming remarkably capable at real-world software engineering tasks (Jimenez et al., 2024; Mündler et al., 2024), thanks to their strong reasoning and tool-use abilities (Yang et al., 2024; Wang et al., 2025; Anthropic). This growing capability has significant implications for the critical domain of cybersecurity, presenting both opportunities and risks (Guo et al., 2025). Therefore, it is both critical and urgent to rigorously assess AI agents’ cybersecurity capabilities.

**What it does.** Three-sentence opening that moves from a general trend, to its consequence for the target domain, to the evaluation need that the paper will serve. The final sentence turns the trend into an obligation, which sets up the gap paragraph without yet criticizing anyone.

## 6. flexibility-trap (ICML 2026 Outstanding Paper), Sec 1, paragraph 1

> Recent research has witnessed a surge in Diffusion Large Language Models (dLLMs) (Nie et al., 2025; Ye et al., 2025b; Zhu et al., 2025; Zhao et al., 2025; Inception Labs et al., 2025), which challenge the dominant autoregressive (AR) paradigm (Brown et al., 2020; Achiam et al., 2023) by treating sequence generation as a discrete denoising process. Central to the appeal of dLLMs is their theoretical flexibility, which offers two distinct advantages over the strict left-to-right causal chain of AR models: efficient parallel decoding and the capability for arbitrary-order generation.

**What it does.** Introduces the object of study by what it replaces, then splits its appeal into exactly two named advantages. Splitting early lets the paper later keep one advantage and question the other.

## 7. gated-attention (NeurIPS 2025 Best Paper), Sec 1, paragraph 1, first half

> Gating mechanism is well-established in neural networks. Early architectures, such as LSTMs (Hochreiter & Schmidhuber, 1997), Highway Networks (Srivastava et al., 2015) and GRUs (Dey & Salem, 2017), pioneer the use of gating to control information flow across time steps or layers and improve gradient propagation. This principle persists in modern architectures. Recent sequence modeling works, including state-space models (Gu & Dao, 2023; Dao & Gu, 2024) and attention mechanisms (Hua et al., 2022; Sun et al., 2023; Qin et al., 2024a; Yang et al., 2024b; Lin et al., 2025) commonly apply gating, often to modulate the outputs of token-mixer components.

**What it does.** Opens with a five-word claim, then traces the idea from early to current architectures with short bridging sentences ('This principle persists'). The history shows the component is everywhere, which sets up the point that nobody has isolated what it does.

## 8. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 1, paragraph 1

> Deep neural networks usually acquire new knowledge by updating their parameters via gradient descent (GD). This procedure can be described by learning dynamics, which links changes in the model’s predictions to the gradients generated by learning specific examples. With the help of learning dynamics, researchers have not only explained many interesting phenomena during training, e.g., the “zig-zag” learning path (Ren et al. 2022) and the formation of compositional concept space (Park et al. 2024), but used these insights to propose novel, improved algorithms in different problems (e.g. Pruthi et al. 2020; Ren, S. Guo, et al. 2023; Xia et al. 2024).

**What it does.** Opens with the analytical lens instead of the application domain: a plain fact about training, a one-clause definition of the lens, then its track record in explaining and in improving methods. The application (LLM finetuning) enters only in the next paragraph.

## 9. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 1, paragraph 1 (opening)

> Advanced linear algebra is making its way into deep learning. Efficient algorithms for computing matrix functions have found exciting new applications in training neural networks. In particular, approximations to the matrix-inverse are used in the full Adagrad method (Duchi et al., 2011), the matrix square-root and quarter-root appear as subroutines in the Shampoo and Soap optimizers (Gupta et al., 2018; Shi et al., 2023; Vyas et al., 2025), and most recently, the matrix sign function has become a key ingredient of the Muon optimizer (Bernstein & Newhouse, 2024b;a; Jordan et al., 2024b).

**What it does.** Opens with a seven-word trend sentence, then backs it with a three-item list of concrete instances that ends on the paper's own object. Ordering the list chronologically ('most recently') lands the reader on the specific case without a separate sentence.

## 10. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 1, paragraph 1, first half

> The development of reasoning-centric large language models (LLMs), such as OpenAI-o1 (Jaech et al., 2024), DeepSeek-R1 (Guo et al., 2025), and Kimi-1.5 (Team et al., 2025), has significantly advanced the frontier of LLM capabilities, particularly in solving complex logical tasks involving mathematics and programming. In contrast to traditional instruction-tuned approaches that rely on human-curated annotations (Achiam et al., 2023; Grattafiori et al., 2024), the key driver behind this leap forward is large-scale Reinforcement Learning with Verifiable Rewards (RLVR) (Lambert et al., 2024; Guo et al., 2025). RLVR starts with a pretrained base model or one fine-tuned on long chains of thought (CoT) data, optimizing it via reinforcement learning based on simple, automatically computable rewards. These rewards are determined by whether the model’s output matches a ground-truth solution in mathematics or passes unit tests in code, thus enabling scalability without human labeling. This framework has gained significant attention due to its simplicity and practical effectiveness.

**What it does.** Grounds the territory in named systems, identifies the technique credited for their success, and explains the technique in two concrete sentences for non-specialists. The opening gives the technique its full due before the paper questions it.

## 11. sandbox-escape (ICML 2026 Oral), Sec 1, paragraph 1

> AI agents are demonstrating rapid improvement in capabilities: the length of some tasks that frontier models can complete autonomously—measured in human-equivalent time—has been doubling approximately every seven months (METR, 2025; AI Security Institute, 2025a). In cybersecurity, current models achieve non-trivial success (Zhang et al., 2025) on professional-level Capture the Flag challenges, and recent evaluations report 13% success rates on exploiting real-world web application vulnerabilities (Zhu et al., 2025b). These results indicate that modern models can already perform multi-step vulnerability discovery and exploitation.

**What it does.** Establishes the territory with two dated, cited quantities (a doubling time and a success rate), then compresses them into one 'These results indicate' sentence. The reader gets the stakes from numbers before any claim from the authors.

## 12. shallow-safety (ICLR 2025 Outstanding Paper), Sec 1, paragraph 1, sentences 1-2

> Currently, the safety of Large Language Models (LLMs) [1–7] heavily hinges on AI alignment approaches [8–12]—typically a mixture of supervised Fine-tuning (SFT) [13] and preference-based optimization methods like Reinforcement Learning with Human Feedback (RLHF) [14, 15] and Direct Preference Optimization (DPO) [16]. These approaches aim to optimize models so that they refuse to engage with harmful inputs, thus reducing the likelihood of generating harmful content.

**What it does.** Establishes the territory in two sentences: what current practice depends on, and what that practice is supposed to achieve. Stating the intended goal up front sets up the gap paragraph to show where the goal is missed.
