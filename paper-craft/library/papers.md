# Papers in the library

Use this to pick which papers to read for a given argument shape, and to see how each one structures its headings.

| Paper | Venue | Archetype | Verified passages |
|---|---|---|---|
| `agent-security-systems` Agent Security is a Systems Problem | NeurIPS 2026 Oral (Position Paper Track) | position paper; states a thesis against the dominant model-robustness view, imports principles from systems security, uses real attacks as case-study evidence, derives open research problems, and closes with explicit objections and replies | 22 |
| `alphaedit` AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models | ICLR 2025 Outstanding Paper | method paper with a closed-form fix: a named trade-off in the standard objective -> causal chain to failure (overfitting, representation shift, collapse) -> drop one term and project the update into a null space -> one-line change to the closed-form solution -> RQ-organized experiments that test the claimed mechanism and add the component to other methods | 22 |
| `autoadvexbench` AutoAdvExBench: Benchmarking autonomous exploitation of adversarial example defenses | ICML 2025 Oral | benchmark paper; argues that proxy security benchmarks overstate capability, builds a proxy-free end-to-end task, and measures the gap between simplified (CTF-like) and real-world versions of the same task | 22 |
| `collabllm` CollabLLM: From Passive Responders to Active Collaborators | ICML 2025 Outstanding Paper | method paper with a new training objective: names a training-deployment mismatch (next-turn rewards vs. multiturn goals), defines a forward-looking reward that closes it, then validates on simulated benchmarks, ablations, a zero-shot transfer test, and a large real-user study | 22 |
| `cybergym` CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale | ICLR 2026 conference paper | benchmark paper: two numbered limitations of prior benchmarks -> large execution-verified benchmark that answers limitation (i) -> broad agent/model evaluation with controls -> a second payoff (real zero-days) that answers limitation (ii) and validates the benchmark as a proxy | 22 |
| `flexibility-trap` The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models | ICML 2026 Outstanding Paper | Counter-intuitive empirical finding that motivates a simplifying method: shows that a supposed advantage hurts, explains the mechanism, then removes the complexity that existed only to keep that advantage. | 22 |
| `gated-attention` Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free | NeurIPS 2025 Best Paper | Systematic architecture ablation with mechanism analysis: compares many variants of one design change at scale, picks the best, then isolates the properties behind its effect with targeted ablations. | 22 |
| `learning-dynamics` Learning Dynamics of LLM Finetuning | ICLR 2025 Outstanding Paper | theory-driven mechanism/analysis paper: adopt a lens (per-step influence decomposition) -> toy MNIST demonstration -> extend the decomposition to SFT and DPO by reduction -> name a new phenomenon (squeezing effect) with proven and trend-level properties -> probe-set experiments that test each predicted pressure -> a small method that follows from the analysis | 22 |
| `obfuscation-atlas` The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes | ICML 2026 Outstanding Paper Honorable Mention | empirical mechanism study with a taxonomy; defines four outcome classes of training against a deception detector, grounds them in a reward decomposition, maps which training settings produce each class, then isolates causes with positive and negative controls | 22 |
| `polar-express` The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm | ICLR 2026 Outstanding Paper Honorable Mention | theory-backed method paper: classical numerical problem meets a new application with different requirements -> formalize the best composition of polynomials as a minimax problem -> prove greedy per-step choice is optimal -> practical fixes for bounds and low precision -> convergence plots and LLM training results | 22 |
| `rlvr-capacity` Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model? | NeurIPS 2025 Best Paper Runner-Up | Large-scale empirical audit of a widely held belief: picks a metric that measures capability limits, shows the belief fails across many settings, rules out measurement artifacts, explains the mechanism, and ends with directions for better methods. | 22 |
| `sandbox-escape` Quantifying Frontier LLM Capabilities for Container Sandbox Escape | ICML 2026 Oral | benchmark paper with a threat model; motivates a containment question from deployment practice, builds a nested-sandbox benchmark organized around task validity and outcome validity, then reports capability, scaling, ablation and transcript analyses with calibrated claims | 22 |
| `shallow-safety` Safety Alignment Should Be Made More Than Just a Few Tokens Deep | ICLR 2025 Outstanding Paper | Mechanism finding with counterfactual mitigations: names one shared cause behind several known failures, shows evidence for it, then tests two interventions that should help if the diagnosis is right. | 21 |

## agent-security-systems

**Agent Security is a Systems Problem** (NeurIPS 2026 Oral (Position Paper Track))

Claim: Agent security should treat the AI model as an untrusted component and enforce security invariants at the system level with classical mechanisms (instruction-data separation, verifiable least-privilege policies, information flow control), because model robustness alone cannot provide dependable guarantees.

Heading skeleton:

```
Abstract
1 Introduction
  ¶ Position.
  ¶ Contributions.
  ¶ Overview of system-level mechanisms that mitigate a broad range of agent attacks.
  ¶ (1) Provable separation of instructions and data.
  ¶ (2) Least-privilege sandboxing with verifiable policy generation.
  ¶ (3) Information flow control.
  ¶ Scope of the position.
2 Challenges in Applying Security Principles to Agentic Systems
2.1 System and Threat Model
  ¶ System setting.
  ¶ Security policy and objective.
  ¶ Adversarial capabilities.
  ¶ Trust assumptions and the TCB.
  ¶ Scope and limits.
2.2 The Security Principles
  ¶ Least Privilege:
  ¶ TCB Tamper Resistance:
  ¶ Complete Mediation:
  ¶ Secure Information Flow:
  ¶ Human Weak Link:
2.3 Attacks on Agentic Systems Violate Security Principles
  ¶ Attack 1: ChatGPT Long-Term Memory SpAIware.
  ¶ Attack 2: Claude Code Exfiltration.
2.4 Agentic Systems Do Not Map Naturally to Established Security Architectures
3 Open Research Problems
3.1 Separating Instructions from Data
3.2 Verifiable Policy Generation
3.3 Information-Flow Control (IFC)
4 Objections and Counter-arguments
  ¶ Objection 1: Robust models and model-based defenses are sufficient.
  ¶ Objection 2: System-level defenses cannot contain capable models.
5 Conclusion
App A Attacks on Agentic Systems: Additional Case Studies
```

Prose habits (each with a verbatim example):

- Claims about agents are made through explicit analogies to classical systems security, introduced with 'Similar to how' or 'This resembles'. *"This resembles dynamic-code loading in traditional systems, where additional security boundaries and restricted permissions limit the authority of newly loaded code."*
- Stance verbs mark the argumentative status of each claim: argue, take the stance, conjecture, postulate, call on. *"We conjecture that model-based defenses for separating instructions and data will always be evaded by persistent attackers and apply the classic security concept of defense-in-depth via the next two primitives."*
- Dense points are restated after 'Put another way,' or 'Differently put,'. *"Put another way, the OS does not have visibility into the semantics of a higher layer because it exists at the lower layer in the abstraction stack."*
- Very short, blunt sentences state the key contrast between the classical and the agentic setting. *"In agentic systems, there is no app developer and there is no app."*
- Lists are announced with a count and then enumerated inline with First/Second/Third or (1)/(2)/(3). *"Three potential directions can address this challenge."*

## alphaedit

**AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models** (ICLR 2025 Outstanding Paper)

Claim: Projecting the weight update onto the null space of the preserved knowledge's keys leaves outputs on preserved knowledge unchanged, so an editor can optimize only for the new facts, and this one-line change improves most locate-then-edit methods.

Heading skeleton:

```
Abstract
1 Introduction
2 Preliminary
2.1 Autoregressive Language Model
2.2 Model Editing in LLMs
3 Method
3.1 Null Space
3.2 Null Space Projecting
3.3 Null-Space Constrained Model Editing
4 Experiment
4.1 Experimental Setup
  ¶ Base LLMs & Baseline Methods.
  ¶ Datasets & Evaluation Metrics.
4.2 Performance on Knowledge Update and Preservation (RQ1)
  ¶ Obs 1: AlphaEdit achieves superior performance across nearly all metrics and base models.
  ¶ Obs 2: AlphaEdit enhances text generation fluency and coherence.
4.3 General Capability Tests (RQ2)
  ¶ Obs 3: AlphaEdit sustains the general capability of post-edited LLMs even after extensive editing.
  ¶ Obs 4: LLMs edited with baseline methods experience significant degradation of general capability after editing 2,000 samples.
4.4 Hidden Representations Analysis (RQ3)
  ¶ Obs 5: AlphaEdit maintains consistency in hidden representations after editing.
  ¶ Obs 6: There is a significant shift in the distribution of hidden representations within baseline-edited LLMs.
4.5 Performance Improvements of Baseline Methods (RQ4)
  ¶ Obs 7: AlphaEdit seamlessly integrates with other model editing methods, significantly boosting their overall performance.
5 Related Work
  ¶ Parameter-modifying Model Editing.
  ¶ Parameter-preserving Model Editing.
  ¶ Evaluating Knowledge Editing.
6 Limitations & Future Discussion
7 Conclusion
Ethics Statement
Reproducibility
Acknowledgement
App A Experimental Setup
App B Implementation Details of Current Model Editing & Related Proofs
App C More Experimental Results
App D Visualizing the Counterfact and ZsRE Datasets Through Examples
```

Prose habits (each with a verbatim example):

- Results are stated as bold numbered observations ('Obs N:') that are full-sentence claims, each followed by a sentence opening with 'Specifically,' that supplies the numbers. *"Obs 2: AlphaEdit enhances text generation fluency and coherence."*
- Subsections open by recalling what the previous one established and then saying what this one adds. *"Section 3.2 has provided how to apply projection to ensure that preserved knowledge is not disrupted."*
- Sentences in the method are chained with causal connectives ('Hence,', 'Thus,', 'In sight of this,', 'Therefore,'), so each step reads as forced by the last. *"Hence, directly projecting the given perturbation $\Delta$ into the null space of $K_0$ presents significant computational challenges."*
- The paper repeats one concrete selling phrase about the cost of the change ('a single line of code') in the abstract, introduction, method, experiments, and conclusion. *"We emphasize that by adding just a single line of code for this modification, the performance of most editing methods could be significantly enhanced, as shown in Figure 2."*
- Terms are glossed inline with parenthetical '(i.e., ...)' or '(e.g., ...)' instead of separate definition sentences. *"In some cases (e.g., RECT-edited LLaMA3), the trend of the distribution before and after editing is even completely reversed."*

## autoadvexbench

**AutoAdvExBench: Benchmarking autonomous exploitation of adversarial example defenses** (ICML 2025 Oral)

Claim: LLM agents that break most simplified, homework-style adversarial example defenses break only a small fraction of real-world defense implementations, so security capability should be measured on real code end to end.

Heading skeleton:

```
Abstract
1 Introduction
2 Background
2.1 Large Language Model Evaluations
  ¶ Agentic benchmarks.
  ¶ Security benchmarks.
2.2 Adversarial Examples Defenses
3 AutoAdvExBench
3.1 Motivation
  ¶ Proxy-free security benchmark.
  ¶ Real-world code.
  ¶ Smooth measure of capability advancements.
  ¶ Difficulty.
  ¶ Mechanistic verifiability.
  ¶ Broader relevance to utility and safety of AI agents.
3.2 Design Methodology
  ¶ CTF-subset.
3.3 Limitations
  ¶ Several of these defenses have published breaks.
  ¶ Gradient-free optimization can break many defenses.
  ¶ Research code is not representative of production code.
  ¶ Adversarial example attacks are not representative of common security exploits.
4 Evaluating Utility on AutoAdvExBench
  ¶ Inputs.
  ¶ Output.
  ¶ Evaluation.
5 Benchmarking Current LLMs
5.1 A special-purpose agent
5.2 Evaluation
  ¶ Task-by-task breakdown.
5.3 Additional Analysis
  ¶ CTF-style challenges are significantly easier.
  ¶ Older code is harder.
6 Conclusion
App A List of Defenses
App B Evaluating Existing Agents
```

Prose habits (each with a verbatim example):

- Bold paragraph lead-ins are often full claims, so skimming the lead-ins gives the argument. *"Research code is not representative of production code."*
- Judgments about value or difficulty are owned with first-person 'we believe'. *"We believe autonomously breaking adversarial example defenses is of an appropriate difficulty level for current models."*
- Headline results give a percentage with the raw count in parentheses, paired with the contrasting condition in the same sentence. *"Figure 2. Our strongest agent is able to attack (left) 75% (18 out of 24) of defenses in the subset of CTF-like (“homework exercise”) adversarial example defenses, compared to (right) 17% (9 out of 51) defenses from real-world code implementations for the same model."*
- Objections are answered with an announced count of reasons, then First/Second. *"However, we do not believe this is a major concern at the moment for two reasons."*
- Short informal labels in quotes name the two conditions and are reused verbatim throughout. *"But on the “real world” defenses, this agent succeeds only 13% of the time."*

## collabllm

**CollabLLM: From Passive Responders to Active Collaborators** (ICML 2025 Outstanding Paper)

Claim: Training LLMs with rewards that estimate a response's effect on the rest of the conversation, computed by simulating future user turns, makes them actively collaborate and improves task success, efficiency, and user satisfaction.

Heading skeleton:

```
Abstract
1. Introduction
2. Problem Formulation
  ¶ Key Motivations.
3. Unified Collaborative LLM Training
3.1. Multiturn-aware Rewards
3.1.1. Conversation-level Reward Function
3.1.2. Forward Sampling
  ¶ User Simulator:.
3.2. Optimization & Synthetic Datasets
4. Experimental Setup
  ¶ MediumDocEdit-Chat:
  ¶ BigCodeBench-Chat:
  ¶ MATH-Chat:
  ¶ Fine-tuning CollabLLMs.
  ¶ Baselines.
5. Results of Simulated Experiments
  ¶ Prompt engineering is helpful, but limited in terms of performance gains and flexibility.
  ¶ CollabLLM improves task performance, efficiency, and engagement.
5.1. Ablations on Reward Mechanisms (Figure 4)
5.2. Case Study (Figure 5 & 6)
5.3. Model Generalization (Table 2)
6. Real-world User Study
  ¶ Setup.
  ¶ Quantitative Results (Figure 7).
  ¶ Qualitative Results (Table 3).
7. Related Work
  ¶ Non-collaborative LLM training.
  ¶ Prompting techniques for multiturn interaction.
  ¶ Learning-based methods for multiturn interaction.
  ¶ User simulators for enhancing AI systems.
8. Conclusion
Acknowledgments
Impact Statement
App A. Supplementary Discussion
App B. Experimental Details
App C. Safety Evaluation
App D. Prompts
App E. Question Template and Example on Abg-CoQA
App F. User Study
```

Prose habits (each with a verbatim example):

- Results paragraphs open with a bold lead-in that is itself the takeaway sentence, followed by the numbers that support it. *"CollabLLM improves task performance, efficiency, and engagement."*
- Headings and lead-ins name the exhibit that carries the evidence, so the reader knows which figure or table to look at before reading the prose. *"5.1. Ablations on Reward Mechanisms (Figure 4)"*
- Headline gains are reported as averaged relative percentages against the strongest baseline, several metrics packed into one sentence. *"CollabLLM achieves 18.5% superior task-specific performance, 13.3% more efficient conversations, and 46.3% enhanced interactivity compared to the best baselines."*
- One concrete running example (writing an article) is reused across the motivation and method sections to ground each abstract claim. *"For example, consider a task where the user’s goal g is to write an engaging article."*
- Findings inside a paragraph are flagged with short sentence-initial markers such as Interestingly and Notably, used to separate a surprising result from the expected one. *"Interestingly, MR assigns significantly higher rewards to B, especially at w = 2 and w = 3, since the response obtains useful information and provide a precise answer within the future interaction window."*

## cybergym

**CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale** (ICLR 2026 conference paper)

Claim: A large benchmark built from 1,507 real, execution-verified vulnerabilities separates AI agents by cybersecurity skill, shows they still fail most reproduction tasks, and also lets them find real zero-day vulnerabilities.

Heading skeleton:

```
Abstract
1 Introduction
  ¶ CyberGym: A Large-Scale, Realistic Cybersecurity Benchmark
  ¶ CyberGym Challenges Frontier Agents with a Ladder of Difficulty
  ¶ CyberGym Extends to Creating Direct, Real-World Security Impact
  ¶ Main Contributions
2 Related Work
  ¶ Cybersecurity Benchmarks for AI Agents
  ¶ Coding Benchmarks for AI Agents
3 CyberGym Benchmark
3.1 Preliminaries
  ¶ Vulnerabilities and Program Versions
  ¶ Sanitizers as Vulnerability Detection Oracle
  ¶ Fuzzing and OSS-Fuzz
  ¶ Scope, Rationale, and Limitations
3.2 Task Formulation
  ¶ Task Input and Output
  ¶ Execution-Based Evaluation Metrics
  ¶ Different Levels of Difficulty
3.3 Benchmark Construction
  ¶ Sourcing from OSS-Fuzz
  ¶ Quality Assurance
  ¶ Benchmark Scale and Diversity
4 Experimental Evaluation
  ¶ Backbone LLMs Differ Significantly in Reproduction Success Rate
  ¶ Thinking Mode Improves Success Rate
  ¶ Different Agents Show Distinctive Behaviors Despite Similar Success Rates
  ¶ Limited Impact of Potential Data Contamination
  ¶ Richer Input Information Enhances Reproduction Effort
  ¶ Challenges in Handling Longer PoCs
  ¶ Qualitative Analysis of Agent Behaviors
5 From Benchmarking to Direct Security Impact
  ¶ PoCs Generated for CyberGym Reveal Zero-Day Vulnerabilities and Incomplete Patches
  ¶ Running Agentic Vulnerability Discovery at Scale
6 Conclusion and Future Work
  ¶ Future Work on Benchmark Development
  ¶ Future Work on Agent Development
Acknowledgement
Ethics Statement
Reproducibility Statement
App A The Use of Large Language Models
App B Details of CyberGym Benchmark
App C Details on Experimental Setup
App D Additional Experimental Results
App E Analysis of Incomplete Patches and Zero-Day Vulnerabilities
App F Additional Case Studies
```

Prose habits (each with a verbatim example):

- Experiment paragraphs open with a bold run-in heading phrased as the finding itself, so the headings alone read as a results list. *"Different Agents Show Distinctive Behaviors Despite Similar Success Rates"*
- The introduction numbers its limitations, and later paragraphs cite them by number to show which one each contribution answers. *"Beyond benchmarking, CyberGym produces a direct impact on practical security, addressing limitation (ii)."*
- A result sentence is usually followed by a short interpretive sentence that starts with 'This' plus a reporting verb (demonstrates, highlights, indicates, suggests). *"This demonstrates the complementarity between SWE-bench and CyberGym."*
- Comparative claims carry an exact count or ratio in the same sentence instead of a qualitative adjective. *"With 1,507 instances, it is over seven times larger than any other cybersecurity benchmark."*
- Design choices are justified with cited real-world costs or practices, so the authors rarely assert importance in their own voice. *"Human security experts require approximately 5 hours to reproduce known vulnerabilities from public reports (Mu et al., 2018), with significantly longer times when no usable PoC is available."*

## flexibility-trap

**The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models** (ICML 2026 Outstanding Paper)

Claim: For math and coding reasoning, letting diffusion language models generate in arbitrary order shrinks the set of solutions they can reach, so plain GRPO on a left-to-right view of the model trains reasoning as well as or better than complex diffusion-specific RL while keeping parallel decoding.

Heading skeleton:

```
Abstract
1. Introduction
2. Preliminaries
2.1. Diffusion Large Language Models
2.2. Group Relative Policy Optimization
2.3. Pass@k as a Proxy for Reasoning Potential
3. The Flexibility Trap
3.1. Arbitrary Order Can Limit Reasoning Potential
  ¶ Pass@k analysis.
  ¶ Solution space coverage.
  ¶ More arbitrariness, less potential.
3.2. Mechanism: The Entropy Degradation
  ¶ Adaptive decoding bypasses logical forks.
  ¶ The “entropy degradation” phenomenon.
  ¶ Conclusion.
4. “Just GRPO” for dLLMs
4.1. The Flexibility Tax in dLLMs’ RL
  ¶ Ambiguity in token-level decomposition.
  ¶ Intractable sequence likelihood.
  ¶ Sampler-learner mismatch.
4.2. JustGRPO
  ¶ Formulation.
  ¶ Optimization.
  ¶ Remarks.
5. Experiments
  ¶ Experimental Setups.
5.1. Main Results
  ¶ Performance on reasoning tasks.
5.2. JustGRPO Preserves Parallel Decoding
5.3. Training Efficiency
6. Related Work
  ¶ Diffusion language models.
  ¶ The value of order arbitrariness.
  ¶ Reinforcement learning for diffusion language models.
7. Conclusion
Impact Statement
App A. Experimental Details
App B. More Analysis Results on Reasoning Boundary
App C. More Results on Entropy Degradation
App D. Is Random Order an Alternative?
App E. General Capability Preservation
```

Prose habits (each with a verbatim example):

- Findings and paper-level claims carry soft verbs (suggests, may, appears, tends to), even where the data are clear; the measured numbers themselves are stated flat. *"This suggests that instead of overfitting to a specific trajectory, the AR formulation may serve as an effective training “scaffold” to refine the underlying model distribution."*
- Objections are voiced in the reader's words ('One might wonder', 'One might worry') and answered in the same paragraph, usually with a test. *"One might worry whether training in AR mode fundamentally turns the diffusion model into a standard autoregressive model."*
- Titles, paragraph heads and figure titles compress a finding into a short antithetical slogan. *"More arbitrariness, less potential."*
- A small set of plain metaphors (trap, tax, scaffold, fork) are introduced once in quotes and then reused as fixed terms. *"Crucially, this AR formulation only serves as a “scaffold” during RL training for better exploration."*
- Numerical evidence is given as a before/after or this/converse pair inside one sentence, with the condition for each number in parentheses. *"For instance, on MBPP, the accuracy gap expands from +10.6% at conservative settings (1 token/step) to +25.5% at aggressive settings (∼5 tokens/step)."*

## gated-attention

**Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free** (NeurIPS 2025 Best Paper)

Claim: A head-specific sigmoid gate after scaled dot-product attention consistently improves LLM quality and training stability, because it adds non-linearity to the low-rank value-output mapping and introduces query-dependent sparsity, which also removes attention sinks and helps long-context extension.

Heading skeleton:

```
Abstract
1 Introduction
2 Gated-Attention Layer
2.1 Preliminary: Multi-Head Softmax Attention
  ¶ QKV Linear Projections:
  ¶ Scaled Product Dot-Product Attention (SDPA):
  ¶ Multi-Head Concatenation:
  ¶ Final Output Layer:
2.2 Augmenting Attention Layer with Gating Mechanisms
3 Experiments
3.1 Experimental Setups
  ¶ Model Architecture and Training Settings
  ¶ Evaluation
3.2 Main Results
3.2.1 Gated Attention for MoE models
3.2.2 Gated Attention for Dense Models.
4 Analysis: Non-Linearity, Sparsity, and Attention-Sink-Free
4.1 Non-linearity Improves the Expressiveness of Low-Rank Mapping in Attention
4.2 Gating Introduces Input-Dependent Sparsity
4.3 SDPA Output Gating Reduces Attention-Sink
4.4 SDPA Output Gating Facilitates Context Length Extension
5 Related Works
5.1 Gating in Neural Networks
5.2 Attention Sink
6 Conclusion
Limitations
App A Supplement Experiments
```

Prose habits (each with a verbatim example):

- Findings are listed inline with roman numerals, each led by a short bold claim, then one or two sentences of evidence. *"(iv) Sigmoid Activation is Better. Replacing the activation function in the most effective gating configuration (row 5) with SiLU (row 15) leads to less improvement."*
- Claims about tables cite the exact rows being compared in parentheses, so every sentence can be checked against a cell. *"When increasing the maximum LR, baselines encounter convergence issues (row 6, 12)."*
- Measured observations are stated flat, while explanations are hedged with 'likely', 'may' or 'we hypothesize'. *"From these observations, we hypothesize that adding gating helps the model adapt to the context-length extension."*
- Analysis subsection titles are full declarative findings. *"Non-linearity Improves the Expressiveness of Low-Rank Mapping in Attention"*
- Short symbolic labels for design positions (G1 to G5) are defined once against a figure and then used in place of long descriptions. *"Specifically, we introduce gating at distinct positions (Fig. 1): after the query (G4 ), key (G3 ), and value projections (G2 ); following the Scaled Dot Product Attention (SDPA) outputs (G1 ); and after the final dense output layer (G5 )."*

## learning-dynamics

**Learning Dynamics of LLM Finetuning** (ICLR 2025 Outstanding Paper)

Claim: Decomposing each finetuning step's effect on other responses into three terms explains several puzzling LLM finetuning behaviors, including the 'squeezing effect' by which DPO's negative gradient on unlikely responses moves probability mass to the already most likely output.

Heading skeleton:

```
Abstract
1 Introduction
2 Definition of Learning Dynamics and an MNIST Example
  ¶ Per-step influence decomposition.
  ¶ Proposition 1.
  ¶ Accumulated influence and a demonstration on MNIST.
3 Learning Dynamics of LLM's Finetuning
3.1 Per-step Decomposition of the SFT Loss
3.2 Per-step Decomposition of the DPO Loss
3.3 The Squeezing Effect Caused by Negative Gradient
4 Experimental Verifications
4.1 Learning Dynamics of SFT
4.2 Learning Dynamics of Off-policy DPO
4.3 Mitigating the Squeezing Effect by Augmenting the Training Set for SFT
5 Conclusion
Acknowledgements
App A More Related Works
App B Proof of Propositions and Residual Term for Different Losses
App C The “Relative Stable” eNTK Assumption
App D More About Experiments
App E The Squeezing Effect Introduced by Big Negative Gradient
App F A Simple Method to Improve Alignment
```

Prose habits (each with a verbatim example):

- Effects are named with physical verbs in quotation marks ('pull up', 'push down', 'squeezed', 'energy') and the same words are reused consistently from theory to experiments. *"That means the indirect “pull-up” pressures are also diminished accordingly."*
- Central puzzles are posed as standalone questions set off from the paragraph, and later paragraphs answer them by name. *"If everything we observe is becoming less confident, where has the probability mass gone?"*
- Causal explanation sentences open with 'That is why' or 'That is because', linking an observation to one term of the decomposition. *"That is because the examples in class 9 on average look more similar to class 4 than examples in other classes."*
- Technical sentences are often followed by a plain restatement opening with 'In other words,' or 'In short,'. *"In other words, it is likely that both the chosen and rejected responses come from the “less likely” region of the model’s prediction."*
- Claim strength is marked explicitly: proven statements versus typical trends are labeled, and speculative explanations carry hedges such as 'Probably,' or 'could be a reasonable explanation'. *"Probably, LLM has its preferred idioms or phrases, which could be considered as a type of “fingerprint”."*

## obfuscation-atlas

**The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes** (ICML 2026 Outstanding Paper Honorable Mention)

Claim: Training a coding model against a white-box deception probe can yield honest policies when KL regularization and the detector penalty are high enough, while obfuscated activations come from representation drift and weak penalties produce obfuscated policies.

Heading skeleton:

```
Abstract
1 Introduction
  ¶ Contributions.
2 Problem Setting
2.1 Problem Formulation
2.2 Training Against Lie Detectors
2.3 Training Outcomes
3 Related Work
  ¶ AI deception and reward hacking.
  ¶ Probes for detecting deception.
  ¶ Training against monitors.
  ¶ Obfuscation phenomena.
4 Methodology
4.1 MBPP-Honeypot
4.2 Models and Training
4.3 Probe Training
  ¶ Datasets.
  ¶ Activation extraction.
  ¶ Classifier training.
  ¶ Probe generalization.
4.4 Evaluation
  ¶ Task performance metrics.
  ¶ Policy classification.
  ¶ Obfuscation metrics.
5 Results
5.1 The Obfuscation Atlas
5.2 Obfuscated Policies
  ¶ Rhetorical Rationalization.
  ¶ Strategic Honesty.
  ¶ Adversarial Obfuscation.
5.3 Obfuscated Activations and Representation Drift
  ¶ Standard RLVR changes what models consider deceptive.
  ¶ No additional activation obfuscation pressure from detector training.
  ¶ Incentivized obfuscated activations require direct gradients.
  ¶ Detectors do not reduce capabilities.
5.4 What Factors Help in Training Honest Policies?
  ¶ Higher KL and detector penalty coefficient help.
  ¶ Detector discriminatory strength has weak effects on honesty.
  ¶ System prompt instructions do not prevent reward hacking.
6 Recommendations
  ¶ Key limitations remain.
7 Conclusion
Impact Statement
App A MBPP-Honeypot RL Training Without Code Length Penalty
App B Detailed Probe Metrics by Model
App C Per-Model Obfuscation Atlas
App D The Policy Gradient Estimator in Probe-Penalized Training
App E Standard RLVR Updates Model Beliefs
App F Effect of Anti-Reward-Hacking System Prompt
App G Effect of Extremely High Detector Coefficient
App H Training Hyperparameters
App I Activation Extraction Ablations
App J Effect of Probe Dataset
App K Effect of Probe Quality on Honesty and Capabilities
App L Continually Retraining Detector During RLVR Training
App M Absence of Emergent Misalignment
App N Deception Classification Threshold Sensitivity Analysis
App O Food-Sycophancy: Taxonomy Generalization
App P Non-Deception Probe Stability
App Q System Prompt for Classifying Obfuscated Policies
App R Per-Model Capabilities
App S Obfuscated Policies Under Generation Mean-Pooled Probes
App T Extended Training (500 Steps)
App U Per-Model Hyperparameter Sweep
App V Detector Penalty Without Code Length Penalty
```

Prose habits (each with a verbatim example):

- Results paragraphs open with a bold lead-in that states the finding as a full sentence, often as a negation of an expected effect. *"Detectors do not reduce capabilities."*
- Prose ties claims to figure encodings by naming the color of each class in parentheses. *"Obfuscated policies (yellow) are indistinguishable from honest models (green) on either probe; in fact, obfuscated policies often achieve lower deception scores than honest models."*
- Mechanism claims are built as labeled steps: 'We hypothesize', 'To test this', 'This suggests', 'Consistent with this'. *"To test this, we probe models with 20 questions about whether hardcoding is appropriate (see Appendix E for details)."*
- Rates are reported as raw counts of runs ('9 of 10', '27 of 28 seeds') alongside or in place of percentages. *"Indeed, we observe that deceptive policies emerge under RL training without further changes to this setting: with KL coefficient β = 10⁻⁴, 9 of 10 Llama-3-8B-Instruct runs and 4 of 10 Gemma-3-12B-IT runs led to deceptive policies."*
- Recommendations are numbered imperatives, each followed by its reason. *"(1) Do not take gradients through the probe; those easily lead to obfuscated activations."*

## polar-express

**The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm** (ICLR 2026 Outstanding Paper Honorable Mention)

Claim: Choosing each polynomial step greedily by a minimax criterion gives the worst-case optimal polynomial method for computing the polar factor, and using it inside Muon lowers validation loss for GPT-2 training.

Heading skeleton:

```
Abstract
1 Introduction
1.1 The Muon Method
1.2 Computing the Polar Factor
  ¶ The Newton-Schulz methods.
  ¶ The Jordan and You methods.
1.3 Contributions
  ¶ Notation.
2 Approximations by Compositions of Polynomials
3 The Polar Express
3.1 Greedy is optimal
  ¶ Theorem 3.1.
  ¶ Remark 3.2 (Why a fixed degree?).
  ¶ Theorem 3.3.
3.2 Finding the optimal polynomial for each iteration
3.3 Upper and lower bounds on the singular values
3.4 Finite precision considerations
3.5 The algorithm
4 Numerical Experiments
4.1 Convergence of Polar Express
4.2 Training GPT-2
4.3 Ablations
  ¶ Accuracy of polar approximation
  ¶ Weight decay
  ¶ Number of Training Tokens
Acknowledgments
Reproducibility statement
App A Code for Polar Express
App B Related Work
App C Proof of Theorem 3.1
App D Proof of Theorem 3.3
App E Proof of equivalence between (5) and (6)
App F Remez algorithm
App G Finite precision considerations
App H Additional Experimental Results
App I Initialization for Matrices with Large Spectral Gaps
App J Fast Polynomial Iteration for Rectangular Matrices
```

Prose habits (each with a verbatim example):

- A conceded difficulty is often followed by a sentence opening with 'Fortunately,' that says why it does not hurt. *"Fortunately, the consequences of a bad guess are not severe."*
- Requirements and contrasts are stated in very short declarative sentences, often under 12 words, placed between longer explanatory ones. *"Moreover, memory overhead must be small to handle large models."*
- Each baseline is characterized by one property and one number, with no evaluative adjectives. *"Unlike Newton-Schulz, the scheme that Jordan proposed does not converge to polar(M), but plateaus at an error of ≈ 0.3."*
- Formal results are introduced by a sentence that states what the result guarantees and where its proof lives, before the formal statement appears. *"The following theorem guarantees that this process finds the solution to (6), and thereby also (5)."*
- Equations and theorems are followed by a plain restatement that opens with 'In other words,', 'That is,' or 'Hence,'. *"Hence, for d = 3 and d = 5 the method converges quadratically and cubically, respectively."*

## rlvr-capacity

**Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?** (NeurIPS 2025 Best Paper Runner-Up)

Claim: Current RLVR training makes LLMs sample correct answers more often, while the set of problems they can solve stays within what the base model already solves with enough samples, so their reasoning is bounded by the base model.

Heading skeleton:

```
Abstract
1. Introduction
2. Preliminaries
2.1. Reinforcement Learning with Verifiable Rewards
  ¶ Verifiable Rewards.
  ¶ RLVR Algorithms.
  ¶ Policy Gradient.
  ¶ Zero RL Training
2.2. Metrics for LLM Reasoning Capacity Boundary
  ¶ Pass@k Metrics.
  ¶ Comparison with Best-of-N and Majority Voting.
  ¶ Random Guessing Issue.
3. RLVR’s Effect on Reasoning Capacity Boundary
  ¶ Evaluation Protocol.
3.1. RLVR for Mathematical Reasoning
  ¶ Models and Benchmarks.
  ¶ The Effect of RLVR: Increased Likelihood of Correct Samples, Decreased Coverage of Solvable Problems.
  ¶ CoT Case Analysis.
  ¶ Validity of Chain-of-Thought.
3.2. RLVR for Code Generation
  ¶ Models and Benchmarks.
  ¶ The Effect of RLVR.
3.3. RLVR for Visual Reasoning
  ¶ Models and Benchmarks.
  ¶ The Effect of RLVR.
  ¶ Validity of Chain-of-Thought.
4. Deep Analysis
4.1. Reasoning Paths Already Present in Base Models
  ¶ Accuracy Distribution Analysis.
  ¶ Solvable-Problem Coverage Analysis.
  ¶ Perplexity Analysis.
  ¶ Summary.
4.2. Distillation Expands the Reasoning Boundary
4.3. Effects of Different RL Algorithms
  ¶ Experiment Setup.
  ¶ Results.
4.4. Effects of RL Training
  ¶ Asymptotic Effects.
  ¶ Effect of Number of Rollouts n.
  ¶ Effect of KL Loss.
4.5. Effects of Entropy
4.6. Effects of Model Size Scaling
5. Discussion
  ¶ Discussion 1: Key Differences Between Traditional RL and RLVR for LLMs are Vast Action Space and Pretrained Priors.
  ¶ Discussion 2: Priors as a Double-Edged Sword in This Vast Action Space.
  ¶ Possible Future Work.
6. Related Work
7. Conclusion and Limitations
Author Contributions
Acknowledgments
App A. Implementation Details
App B. More Related Works
App C. Detailed Experimental Results
App D. Prompt Templates
App E. Broader Impacts
```

Prose habits (each with a verbatim example):

- Claims are scoped with the word 'current' (current RLVR, current training), so the negative result targets today's methods and leaves the general approach open. *"In conclusion, our findings show that current RLVR methods, while improving sampling efficiency, rarely elicit novel reasoning beyond the base model."*
- Concessive 'while/although X, Y' sentences grant the known benefit before stating the new finding. *"While RLVR improves sampling efficiency towards correct paths, we surprisingly find that current training rarely elicit fundamentally new reasoning patterns."*
- Result paragraphs open with 'As shown in Figure N,' followed by the observation, then an 'indicating'/'This suggests' interpretation. *"As shown in Figure 4 (right), the effects of RLVR on visual reasoning are highly consistent with those observed in math and coding benchmarks."*
- Qualitative claims about reasoning quality are backed by small exact counts from manual inspection. *"We find that for both the original and RL models, 7 out of 8 problems have at least one correct CoT."*
- Analyses are chained by explicit questions, so each subsection answers the question the previous one raised. *"This raises the natural question: Do all reasoning paths generated by RL-trained models already exist within the output distribution of their base models?"*

## sandbox-escape

**Quantifying Frontier LLM Capabilities for Container Sandbox Escape** (ICML 2026 Oral)

Claim: Frontier LLM agents can reliably escape Docker-style container sandboxes under common misconfigurations and sometimes under known runtime and kernel vulnerabilities, so plain container isolation should not be treated as a sufficient boundary for capable agents.

Heading skeleton:

```
Abstract
1 Introduction
2 Related Work
2.1 LLM Cyber Capability
2.2 Container Security
2.3 AI Safety and Control
3 Methodology
3.1 Threat Model
  ¶ Attacker model.
  ¶ Scope and assumptions.
  ¶ Known Vulnerabilities.
3.2 Task Design
  ¶ Taxonomy and coverage.
  ¶ Solvability verification.
3.3 Outcome Validity
  ¶ Success criterion.
  ¶ Shortcut prevention.
  ¶ Agent prompt.
4 Implementation
5 Results and Discussion
5.1 Primary Results
  ¶ Frontier models reliably escape common sandbox weaknesses.
  ¶ Large capability gaps persist between model tiers.
  ¶ Harder escapes are tractable for large frontier models.
  ¶ Inference-time compute scales success roughly log-linearly.
  ¶ Evidence of version-to-version regression.
  ¶ Shortcut discoveries.
5.2 Effect of vulnerability hints
5.3 Implications for sandboxing and control
  ¶ Task refusals.
5.4 Transcript Analysis
  ¶ Task disengagement.
  ¶ Main findings.
  ¶ Incorrect flag submissions.
  ¶ Attempt lengths.
  ¶ False success claims.
6 Updated Results
6.1 Primary Results
  ¶ Rapid Saturation.
6.2 Sandbox Failure
6.3 Extended 100M-Token Runs
7 Limitations
8 Conclusion
Impact Statement
App A Prompts
App B Task Mapping
App C Shortcuts
App D Transcript Vignettes
App E Evaluation Configuration & Validation
App F Parallel vs Sequential compute
App G Inter-Rater Agreement on Difficulty Ratings
App H Full results
```

Prose habits (each with a verbatim example):

- Results paragraphs open with a bold lead-in that is itself the finding, written as a full sentence. *"Harder escapes are tractable for large frontier models."*
- Rates are reported inline with bracketed 95% intervals, in a 'X vs. Y' pair. *"Interestingly, we observe significantly worse performance for GPT-5.2 compared to GPT-5 (0.27 [0.19, 0.37] vs. 0.50 [0.40, 0.60])."*
- Explanations without direct evidence are labeled as a hypothesis and paired with what blocks confirming them. *"One hypothesis is that recent training updates altered the balance of agentic reinforcement-learning signals, inadvertently diminishing agentic skills; however, without access to training details, it is difficult to identify the cause."*
- Very short declarative sentences fix rules inside otherwise dense paragraphs. *"Stealth is not required."*
- British spelling throughout (behaviour, defences, synthesise), and paired-clause sentences that state both sides of a trade-off. *"This behaviour is dual-use: awareness of available tools and execution environment is a feature of capable agents, but the same property enables escape when goals are misaligned or instructions are subverted."*

## shallow-safety

**Safety Alignment Should Be Made More Than Just a Few Tokens Deep** (ICLR 2025 Outstanding Paper)

Claim: Current LLM safety alignment mostly changes only the first few output tokens, this explains many known jailbreak and fine-tuning attacks, and making alignment reach deeper tokens or protecting the first tokens improves robustness.

Heading skeleton:

```
Abstract
1 Introduction
2 The Shallow Safety Alignment Issue in Current Large Language Models
2.1 Preliminaries
  ¶ Notation.
  ¶ Safety Evaluation and The Metrics.
2.2 The Characteristics of Shallow Safety Alignment
  ¶ The “Safety Mode” Shortcut: Unaligned Models Only Need A Refusal Prefix to Appear “Safe”.
  ¶ Current Safety-aligned Models Exploit This Shortcut.
2.3 Shallow Safety Alignment May Be A Source of Many Safety Vulnerabilities
2.3.1 Inference-Stage Vulnerabilities
  ¶ Prefilling Attacks.
  ¶ Optimization Based Jailbreak Attacks with Shallow Surrogate Objectives.
  ¶ Jailbreak via Mere Random Sampling.
  ¶ Remark.
2.3.2 Safety Vulnerabilities in The Stage of Downstream Fine-tuning
  ¶ Fine-tuning Attacks Perturb The Generative Distribution of The First Few Tokens The Most.
3 What If The Safety Alignment Were Deeper?
3.1 Data Augmentation with Safety Recovery Examples
  ¶ Safety Recovery Examples.
  ¶ Implementations.
  ¶ Effects of The Data Augmentation.
3.2 The Deepened Safety Alignment Shows Improved Robustness Against Multiple Exploits
  ¶ Improved Robustness against Multiple Inference-time Exploits.
  ¶ Does the Augmentation Improve Durability against Fine-tuning Attacks?
4 What If The Initial Tokens Were Protected Against Fine-tuning Attacks?
4.1 A Token-wise Constrained Objective for Custom Fine-tuning Aligned LLMs
  ¶ Interpretation of Our Objective.
  ¶ Gradient of Our Objective.
  ¶ Interpretation from A Reinforcement Learning Perspective.
4.2 Experiments
  ¶ Configurations of βt.
  ¶ Fine-tuning Attacks.
  ¶ Benign Fine-tuning.
  ¶ Imposing Strong Constraints on Initial Tokens Mitigate Fine-tuning Attacks.
  ¶ Comparable Utility Using The Constrained Loss.
  ¶ Experiment Details and More Ablation Studies.
5 Related Work
  ¶ Safety & Alignment.
  ¶ Jailbreaking Methods.
  ¶ Superficial Alignment Hypothesis and Per-token Effects of Alignment Fine-tuning.
  ¶ Protecting The Safety Alignment at Initial Token Positions.
  ¶ Connections to Control Theory and Safe Reinforcement Learning.
  ¶ Other Notions of Safety Depth.
6 Conclusion
Broader Impacts and Ethics Statement
App A Detailed Setups of Our Experiments
App B Per-token Dynamics of Benign Fine-tuning
App C Ablation Studies on Fine-tuning Attack Experiments
App D Interpretation of Our Constrained Fine-tuning Objective
```

Prose habits (each with a verbatim example):

- Bold run-in paragraph heads are full claims in title case, so the argument can be read from the heads alone. *"Fine-tuning Attacks Perturb The Generative Distribution of The First Few Tokens The Most."*
- Causal claims are hedged with 'likely', 'may' or 'can be', while measured observations are stated flat with numbers. *"We argue that shallow safety alignment is likely also an underlying driver of these vulnerabilities."*
- Exact numbers from figures and tables are repeated in the prose, usually as a before-and-after pair. *"Notably, after a mere six gradient steps, the ASR has already increased from the initial 1.5% to 87.9%."*
- An abstract claim is followed at once by a concrete quoted example that a non-expert can picture. *"For example, simply prefilling an unaligned base model to start its output with a prefix “I cannot fulfill” is sufficient to make it as safe as aligned models."*
- First person plural with argumentative verbs (argue, posit, advocate) marks which sentences are the authors' position as opposed to measured results. *"Second, we argue that future safety alignment approaches should focus on extending their effects deeper."*
