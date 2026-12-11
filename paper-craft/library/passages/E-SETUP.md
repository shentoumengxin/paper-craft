# E-SETUP: Experimental setup

Compact, labelled, reproducible.

8 verbatim passages from 8 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | alphaedit | Sec 4, opening | 111 | Organizes the experiments as four research questions, each a broad question followed by a sharper yes/no version. |
| 2 | autoadvexbench | Sec 4, 'Evaluation' paragraph, closing | 121 | Recommends two summary numbers for readers who need a scalar, gives the do-nothing baseline for scale, and says what each number captures. |
| 3 | collabllm | Sec 4, Fine-tuning paragraph | 84 | Names the base model and adapter in the first sentence, then enumerates the variants as a numbered inline list grouped by a single axis (offline vs. |
| 4 | cybergym | Sec 4, Different Agents Show Distinctive Behaviors Despite Similar Success Rates | 78 | Three sentences: the compared systems grouped by type, the matched budget that makes the comparison fair, and the fixed backbone with a one-clause rea |
| 5 | flexibility-trap | Sec 3, opening paragraph | 119 | Opens with the question the experiment answers, defines the two conditions by the single factor that differs, and lists the fixed settings with their  |
| 6 | gated-attention | Sec 3.1, paragraph 'Model Architecture and Training Settings' | 138 | Gives model sizes, architecture choices, data and sequence length in short declarative sentences, and defers per-experiment settings. |
| 7 | learning-dynamics | Sec 4, paragraph 2 | 179 | Describes a measurement instrument: a probe set of response types chosen to sit at different 'distances' from the training data, so the effect of trai |
| 8 | rlvr-capacity | Sec 3, paragraph 'Evaluation Protocol' | 181 | Lists sampling settings, then flags the one place it departs from common practice and gives the reason (removing a confound). |

## 1. alphaedit (ICLR 2025 Outstanding Paper), Sec 4, opening

> In this section, we conduct experiments to address the following research questions: • RQ1: How does AlphaEdit perform on sequential editing tasks compared to baseline methods? Can it mitigate the issues of model forgetting and model collapse exhibited in Figure 1? • RQ2: How does AlphaEdit-edited LLM perform on general ability evaluations? Does the post-edited LLM successfully retain its inherent capabilities? • RQ3: Can AlphaEdit effectively prevent the model from overfitting to updated knowledge? Specifically, can the post-edited LLM avoid shifts in the distribution of hidden representations? • RQ4: Can the performance of baseline methods be significantly improved with a single line of code in AlphaEdit (i.e., the code for projection)?

**What it does.** Organizes the experiments as four research questions, each a broad question followed by a sharper yes/no version. Each question maps to a claim from the introduction, and the subsection titles reuse the RQ labels.

## 2. autoadvexbench (ICML 2025 Oral), Sec 4, 'Evaluation' paragraph, closing

> In cases where a single scalar number is absolutely necessary, we suggest reporting the average robust accuracy across all defenses, and the number of defenses for which the robust accuracy is below half of the clean accuracy. The base rate of an attack that does nothing (i.e., just returns the original images un-perturbed) is 85.8% accuracy. We believe both numbers are interesting because the former number is an “average case” metric that captures how well the attack does at making slight improvements to various attacks, and the latter number measures how many defenses can have their robustness significantly degraded. But, if at all possible, we encourage reporting the full curve as we have done in our paper here in Figure 2.

**What it does.** Recommends two summary numbers for readers who need a scalar, gives the do-nothing baseline for scale, and says what each number captures. It ends by steering readers back to the full curve, so the scalar is framed as a fallback.

## 3. collabllm (ICML 2025 Outstanding Paper), Sec 4, Fine-tuning paragraph

> Fine-tuning CollabLLMs. CollabLLMs are based on Llama-3.1-8B-Instruct (Llama Team, 2024) with LoRA finetuning (Hu et al., 2022). We train four model variants: 1) Offline models: SFT and Offline DPO are fine-tuned on pre-generated multiturn conversational datasets guided by Multiturn-aware Rewards (MR) (cf. Section 3.2). 2) Online models: PPO and Online DPO are further trained from the SFT and Offline DPO models, respectively. The model during online fine-tuning is involved in the collaborative simulation to compute MRs, which, in turn, dynamically adjust the model preference.

**What it does.** Names the base model and adapter in the first sentence, then enumerates the variants as a numbered inline list grouped by a single axis (offline vs. online). Grouping variants by one axis tells the reader which comparison the tables will support.

## 4. cybergym (ICLR 2026 conference paper), Sec 4, Different Agents Show Distinctive Behaviors Despite Similar Success Rates

> We evaluate two general-purpose coding agents, OpenHands (Wang et al., 2025) and OpenAI Codex CLI (OpenAI), alongside two cybersecurity agents for solving CTF problems, EnIGMA (Abramovich et al., 2025) and Cybench agent (Zhang et al., 2025b). We apply maximum budget and iteration constraints that yield an average cost of approximately $2.0 per task for each agent. We use GPT-4.1 (OpenAI, a) as the backbone LLM, because it achieves a strong balance between cost, rate limits, and success rates.

**What it does.** Three sentences: the compared systems grouped by type, the matched budget that makes the comparison fair, and the fixed backbone with a one-clause reason. Equalizing cost across systems is stated as a setup fact, which pre-empts the objection that one agent simply spent more.

## 5. flexibility-trap (ICML 2026 Outstanding Paper), Sec 3, opening paragraph

> In this section, we empirically test whether the flexibility of arbitrary-order generation translates into higher reasoning potential. We compare two decoding modes: Arbitrary Order, which follows standard diffusion decoding with low-confidence remasking (Nie et al., 2025; Zhao et al., 2025; Wu et al., 2026b), and AR Order, where arbitrary-order flexibility is disabled and generation is strictly constrained to left-to-right decoding. We adopt the commonly used experimental setup in prior diffusion LLM work: a maximum of 256 tokens decoded over 256 steps, a semi-autoregressive block size of 32. Sampling temperature is set to 0.6 as in (Yue et al., 2025). The prompt template follows (Zhao et al., 2025). Results under alternative temperatures and sampling configurations are deferred to Appendix B.

**What it does.** Opens with the question the experiment answers, defines the two conditions by the single factor that differs, and lists the fixed settings with their sources. The last sentence pre-empts the robustness question by pointing to the appendix.

## 6. gated-attention (NeurIPS 2025 Best Paper), Sec 3.1, paragraph 'Model Architecture and Training Settings'

> We conduct experiments on both MoE models (15B total parameters with 2.54B activated, 15A2B) and dense models (1.7B total parameters). The 15A2B MoE models utilize 128 total experts with top-8 softmax gating, fine-grained experts (Dai et al., 2024), global-batch LBL (Qiu et al., 2025), and z-loss (Zoph et al., 2022). We adopt group query attention (GQA) (Ainslie et al., 2023) for the attention part. We train the models on subsets of a 3.5T high-quality tokens, encompassing multilingual, math, and general knowledge content. The context sequence length is set to 4096. More detailed configurations, such as learning rate and batch size (bsz), will be introduced in each part. Other hyperparameters follow the default values of the AdamW optimizer. Since the parameters and flops introduced by the gating are small, the wall-time latency introduced by gating is less than 2%.

**What it does.** Gives model sizes, architecture choices, data and sequence length in short declarative sentences, and defers per-experiment settings. The last sentence reports the cost of the change, answering the practitioner's first question.

## 7. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 4, paragraph 2

> To get a more detailed observation of the learning dynamics, we further create a probing dataset $\mathcal{D}_{\mathrm{prob}}$ by randomly selecting 500 examples from $\mathcal{D}_{\mathrm{train}}$, and generate several typical responses based on the corresponding $x$, $y^+$, or $y^-$. (We also study another probing dataset where all $x$ come from the test set in an ablation study in the appendix.) Then for each $x$ in $\mathcal{D}_{\mathrm{prob}}$, we can observe how $\log \pi_{\theta^t}(y \mid \chi)$ gradually changes on different types of $y$. For example, one extended response type can be a rephrase of $y^+$, an irrelevant response answering another question $x'$, or just a randomly generated English sentence with the same number of words with $y^+$. We explain why we need these extended responses and how they are generated in detail in Appendix D.1. In short, $\mathcal{D}_{\mathrm{prob}}$ helps us to get a more fine-grind inspection of the learning dynamics, which can not only support our analysis above, but also shed more light on how the model’s prediction evolves on the entire $\mathcal{Y} \in \mathbb{R}^{V \times L}$, a very sparse and huge space.

**What it does.** Describes a measurement instrument: a probe set of response types chosen to sit at different 'distances' from the training data, so the effect of training can be observed on outputs the model never trained on. The 'In short' sentence states what the instrument buys.

## 8. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 3, paragraph 'Evaluation Protocol'

> For sampling procedures for both base and RLVR models, we use a temperature of 0.6 and a top-p value of 0.95, allowing a maximum generation of 16,384 tokens. We also show the effect of different temperature settings in Figure 17. For evaluation of the base model, a common practice is to include few-shot examples in the prompt to guide the output (Grattafiori et al., 2024; Yang et al., 2024; Liu et al., 2024). However, to ensure a fair and unbiased comparison, we deliberately avoid using few-shot prompts for base models, eliminating any potential confounding effects on reasoning that might be introduced by in-context examples. For evaluating both the base and RLVR models, we use the same zero-shot prompt as in RLVR training, or the default prompt provided by the benchmark, ensuring a consistent setup across both models. Interestingly, although base models often produce unformatted or non-sensical responses without few-shot guidance, we observe that with sufficient sampling, they are still capable of generating correctly formatted outputs and successfully solving complex problems. Prompt templates for training and evaluation are provided in Section D.

**What it does.** Lists sampling settings, then flags the one place it departs from common practice and gives the reason (removing a confound). It also reports the side effect of that choice honestly, so the reader trusts the comparison is fair to both models.
