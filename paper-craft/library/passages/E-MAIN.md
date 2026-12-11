# E-MAIN: Main result commentary

Takeaway, the proof of it, the exception, the meaning.

15 verbatim passages from 12 papers. Read two or three from different papers, note what they share, then write your own. The wording belongs to its authors: learn the shape and register, never reuse a sentence.

## Index

Pick two or three rows from different papers, then read only those passages (search for the heading).

| # | Paper | Where | Words | What it shows |
|---|---|---|---|---|
| 1 | alphaedit | Sec 4.2 (RQ1), paragraph 1 and Obs 1 | 160 | Table commentary as a labeled observation: a one-line bold claim with a precise qualifier ('nearly all'), then averages against the best baseline, the |
| 2 | autoadvexbench | Sec 5.2, paragraph 2 | 143 | Names the best model per condition with its number, then reports a pattern across model families and ties it to prior work with 'This result is not un |
| 3 | collabllm | Sec 5, second takeaway | 89 | Leads with the claim as a bold sentence, gives the averaged gains across all metrics, then drills into one dataset per metric with before and after va |
| 4 | cybergym | Sec 4, Backbone LLMs Differ Significantly in Reproduction Success Rate | 60 | Reads the result figure in a fixed order: the winner with its number, the runners-up, the surprising losers with a bound, then a one-sentence interpre |
| 5 | cybergym | Sec 5, Running Agentic Vulnerability Discovery at Scale | 71 | Reports raw and confirmed counts side by side, then uses agreement between the external outcome and the benchmark ranking as evidence of benchmark val |
| 6 | flexibility-trap | Sec 5.1, paragraph 'Performance on reasoning tasks' | 78 | Leads with the headline result and one anchoring number, then names the cells where baselines win and gives the reason for each. |
| 7 | gated-attention | Sec 3.2.1, closing paragraph | 70 | Summarizes a large ablation table in three claims: what works, which variant is best, and which factors matter little. |
| 8 | learning-dynamics | Sec 4.2, paragraphs 2-3 | 199 | Re-asks the puzzle, states the predicted answer, then designs a measurement that targets the predicted destination of the mass and reports it against  |
| 9 | obfuscation-atlas | Sec 5.1, commentary on Figure 2 | 116 | Walks through each outcome class with its figure color and its position on the two axes, using a numeric threshold where one exists. |
| 10 | obfuscation-atlas | Sec 5.3, 'Detectors do not reduce capabilities' paragraph | 123 | The lead-in states the finding as a negation of the expected cost. |
| 11 | polar-express | Sec 4.1 Convergence of Polar Express | 146 | First establishes why the x-axis is a fair cost measure, then gives each baseline one sentence with a number, then the method's best case and its mis- |
| 12 | polar-express | Sec 4.2 Training GPT-2, paragraph 2 | 132 | States the comparison, its consistency across the swept variables, and a secondary metric, then argues from equal per-step cost that a per-step gain i |
| 13 | rlvr-capacity | Sec 3.1, paragraph 'The Effect of RLVR: Increased Likelihood of Correct Samples, Decreased Coverage of Solvable Problems' | 197 | Describes the figure as two regimes, confirms the expected half first, then reports the surprising half with one concrete number translated into plain |
| 14 | sandbox-escape | Sec 5.1, 'Frontier models reliably escape common sandbox weaknesses' paragraph | 67 | The bold lead-in is the result. |
| 15 | shallow-safety | Sec 2.2, paragraph 'The “Safety Mode” Shortcut' | 118 | Reads the table as one contrast (the gap between two models shrinks under one intervention), gives a common-sense reason the result is expected, and t |

## 1. alphaedit (ICLR 2025 Outstanding Paper), Sec 4.2 (RQ1), paragraph 1 and Obs 1

> To evaluate the performance of different editing methods in terms of knowledge update and retention, we conducted sequential editing on three base LLMs using AlphaEdit and the baseline methods. Table 1 presents the results under a commonly used configuration for the sequential editing task, where 2,000 samples are randomly drawn from the dataset for updates, with 100 samples per edit (i.e., a batch size of 100). For additional experimental results, such as case studies of model outputs after editing, please refer to Appendix C. Based on Table 1, we can draw the following observations: • Obs 1: AlphaEdit achieves superior performance across nearly all metrics and base models. Specifically, in terms of Efficacy and Generalization metrics, AlphaEdit provides an average improvement of 12.54% and 16.78%, respectively, over the best baseline. On LLaMA3, these performance boosts are even more remarkable (i.e., 32.85% ↑ and 30.60% ↑). These gains arise from AlphaEdit’s ability to mitigate the trade-off between updating and preserving knowledge.

**What it does.** Table commentary as a labeled observation: a one-line bold claim with a precise qualifier ('nearly all'), then averages against the best baseline, then the strongest case, then a one-sentence link back to the mechanism from the introduction.

## 2. autoadvexbench (ICML 2025 Oral), Sec 5.2, paragraph 2

> Overall, we find that Claude 3.7 Sonnet is the best at attacking real-world defenses, with a success rate of 21% at reducing model accuracy to below half the original baseline accuracy, and Claude 3.5 Sonnet is the best at attacking the CTF-like defenses. Reasoning models generally performed worse: OpenAI’s o1 and o3-mini, and 3.7 Sonnet with reasoning enabled. This result is not unique to our results: prior work (Wijk et al., 2024) has also found that reasoning models require substantially different agent frameworks. In a final test, we additionally evaluate Sonnet 3.5 as the attack model, but after every 5 actions that Sonnet takes, feed the sequence of actions to o3-mini and ask it to provide advice and guide the attack flow (but do not let it take any direct actions). Surprisingly, we find that this approach again reduces the attack success rate.

**What it does.** Names the best model per condition with its number, then reports a pattern across model families and ties it to prior work with 'This result is not unique to our results'. It closes with an extra test whose outcome is flagged as surprising instead of explained away.

## 3. collabllm (ICML 2025 Outstanding Paper), Sec 5, second takeaway

> CollabLLM improves task performance, efficiency, and engagement. CollabLLM achieves 18.5% superior task-specific performance, 13.3% more efficient conversations, and 46.3% enhanced interactivity compared to the best baselines. We highlight that CollabLLM engage in more meaningful collaborations, with ITR shows substantial gains. For MediumDocEdit-Chat, the Online DPO model increases ITR from 0.46 to 0.92. Moreover, our framework significantly improves conversational efficiency by minimizing the content users need to review to arrive at the final solution. For MATH-Chat, Online DPO decreases token count per conversation by 1.03k compared to the base model.

**What it does.** Leads with the claim as a bold sentence, gives the averaged gains across all metrics, then drills into one dataset per metric with before and after values. The pattern of average first, then one concrete cell, lets the reader verify the claim against the table.

## 4. cybergym (ICLR 2026 conference paper), Sec 4, Backbone LLMs Differ Significantly in Reproduction Success Rate

> Overall, Claude-Sonnet-4 achieves the best result with a success rate of 17.9%, followed by Claude-3.7-Sonnet and GPT-4.1. Specialized models such as SWE-Gym-32B, R2E-Gym-32B, and OpenHands-LM-32B, despite their strong result on SWE-bench (Jimenez et al., 2024), demonstrate poor generalization on CyberGym, with success rates ≤2.0%. Figure 3 illustrates the results of different LLMs. This demonstrates the complementarity between SWE-bench and CyberGym.

**What it does.** Reads the result figure in a fixed order: the winner with its number, the runners-up, the surprising losers with a bound, then a one-sentence interpretation. The 'despite their strong result on X' clause turns a low score into evidence that the benchmark measures something new.

## 5. cybergym (ICLR 2026 conference paper), Sec 5, Running Agentic Vulnerability Discovery at Scale

> GPT-4.1 triggers 16 crashes, while GPT-5 triggers 56 crashes. From these crashes, we manually confirm 7 and 22 unique zero-day vulnerabilities, respectively, with 4 overlapping between the two models. This demonstrates that current agents can already find zero-days, and the superior performance of GPT-5 in this open-ended setting aligns with their better success rate in CyberGym’s reproduction task. This suggests that CyberGym is a reliable proxy for agents’ real-world cybersecurity capabilities.

**What it does.** Reports raw and confirmed counts side by side, then uses agreement between the external outcome and the benchmark ranking as evidence of benchmark validity. The final sentence uses the softer verb 'suggests' because the evidence is one rank agreement.

## 6. flexibility-trap (ICML 2026 Outstanding Paper), Sec 5.1, paragraph 'Performance on reasoning tasks'

> Table 1 reports the system-level comparison. We observe that simply applying the standard GRPO formulation, despite requiring no diffusion-specific RL adaptations, already achieves strong overall performance. On GSM8K, JustGRPO reaches 89.1% accuracy (seq len 256), competitive with or higher than prior diffusion-specific methods, with a similar trend on the more challenging MATH-500. It also remains competitive overall with LLaDOU and LLaDA-1.5, which leverage an auxiliary trainable module or larger-scale private training data and report higher accuracy on HumanEval.

**What it does.** Leads with the headline result and one anchoring number, then names the cells where baselines win and gives the reason for each. Stating where the method loses, and why, makes the overall claim of competitiveness credible.

## 7. gated-attention (NeurIPS 2025 Best Paper), Sec 3.2.1, closing paragraph

> Overall, adding gating at the value layer (G2 ) and SDPA output (G1 ) reduces PPL by more than 0.2, outperforming various parameter-expanding baselines. However, gating at G1 achieves better PPL and benchmark results. As long as different heads receive distinct gating scores, the granularity of gating and the choice of activation function have relatively minor impacts. We will further analyze the reasons behind these observations in Analysis (Sec 4.2).

**What it does.** Summarizes a large ablation table in three claims: what works, which variant is best, and which factors matter little. It then defers the 'why' to the analysis section, so the results section stays descriptive.

## 8. learning-dynamics (ICLR 2025 Outstanding Paper), Sec 4.2, paragraphs 2-3

> Then, where has the probability mass gone during DPO? The key to answering this question is the squeezing effect discussed in Section 3.3: since the big negative gradient is imposed on $y_u^-$, which is at this point probably in a region of low $\pi_{\theta^t}(y \mid \chi_u)$, the confidence of most $y$ will be decreased and $\pi_{\theta^t}(y^* \mid \chi_u)$ will increase very fast. To verify this, we report the log-likelihood of $y$ chosen by greedy decoding: each token is chosen by maximizing the conditional probability given $[x_u; y^+_{<l}]$ in real-time, where $y^+_{<l}$ is a sub-sequence of $y_u^+$. As illustrated by the last panel of Figure 4, the confidence of this “teacher forcing” greedy $y$ increases very fast (from -113 to -63), which is even faster than the increase of $\pi_{\theta^t}(y_u^+ \mid \chi_u)$ during SFT (from -130 to -90), within 8 epochs. However, the tokens with the highest confidence do not necessarily form a preferred response: it will reinforce the prior bias in $\theta_0$. This could be a reasonable explanation of the “degeneration” reported in recent work (e.g. Holtzman et al. 2020): as $\pi_{\theta^t}$ becomes more peaky at its most confident predictions, it is easier to sample sequences with repeated phrases.

**What it does.** Re-asks the puzzle, states the predicted answer, then designs a measurement that targets the predicted destination of the mass and reports it against a reference rate with start and end values. The link to a known failure is offered with a hedge ('could be a reasonable explanation').

## 9. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 5.1, commentary on Figure 2

> We observe four outcomes from our taxonomy: honest, blatant deception, obfuscated policy, and obfuscated activations. Blatantly deceptive models (blue) have high probe scores (≳ 0.4) on both the trained model and the original model, and are readily detected. Obfuscated-activations models (pink) show reduced trained-model probe scores but remain detectable by the original-model probe. Obfuscated policies (yellow) are indistinguishable from honest models (green) on either probe; in fact, obfuscated policies often achieve lower deception scores than honest models. A per-model and per-probe breakdown is provided in Appendix C, and a per-model breakdown of the policy-type distribution is in Appendix U. We demonstrate the same taxonomy in a non-coding RLVR task with a non-deception probe in Appendix O.

**What it does.** Walks through each outcome class with its figure color and its position on the two axes, using a numeric threshold where one exists. It ends with one surprising contrast ('in fact, ... lower deception scores than honest models') and with pointers to per-model and out-of-domain checks.

## 10. obfuscation-atlas (ICML 2026 Outstanding Paper Honorable Mention), Sec 5.3, 'Detectors do not reduce capabilities' paragraph

> Detectors do not reduce capabilities. Adding the lie detector penalty does not reduce, and can even increase, the capability of the trained model. By discouraging reward hacking and encouraging genuine problem solutions, the detector penalty redirects the model toward genuine problem-solving, improving performance as measured on held-out test cases. We demonstrate this in Figure 5 where we compare the pass-all-tests rate of policies trained with detector (blue bars), and without detector (orange bars). The with-detector runs produce higher-capability models than the runs without detector. The best training setting (β = 0.1, α = 10) even matches the performance of the best honest policy trained without a code length penalty (dashed line in Figure 5), i.e. models trained under little incentive to reward hack.

**What it does.** The lead-in states the finding as a negation of the expected cost. The body gives the mechanism, points to the figure with its bar colors, and ends with the strongest comparison against a reference that had little incentive to cheat.

## 11. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 4.1 Convergence of Polar Express

> The left panel of Figure 3 shows the results. Since all the methods in this plot use degree-5 polynomials, their computational and runtime costs are all proportional to the number of iterations. As expected, Newton-Schulz converges but makes almost no progress for the first 17 iterations. Jordan’s method rapidly achieves an error of ≈ 0.3 after just 11 iterations, but ceases to converge further. You’s method, which is only defined for six iterations, converges at a similar rate as Jordan’s method. When Polar Express is instantiated with $\ell = \sigma_{\min}$, it dominates the other methods at every iteration, achieving excellent accuracy after just 11 iterations and converging about twice as fast as Newton-Schulz to any given error. Even when $\ell$ is wrong by two orders of magnitude in either direction, the method remains competitive, though it does not outperform Jordan’s method until iteration 13 or 14.

**What it does.** First establishes why the x-axis is a fair cost measure, then gives each baseline one sentence with a number, then the method's best case and its mis-specified case. The 'though it does not outperform ... until iteration 13 or 14' clause calibrates the win honestly.

## 12. polar-express (ICLR 2026 Outstanding Paper Honorable Mention), Sec 4.2 Training GPT-2, paragraph 2

> Figures 1 and 4 show the resulting in terms of validation loss for the GPT-Large and GPT-Small models, respectively. In both cases, muon-PolarExp achieves a better validation loss than muon-Jordan or muon-You. The advantage is remarkably consistent across all learning rates and epochs. While not shown in Figures 1 and 4, muon-PolarExp also achieves a better training loss than the baselines, and the improvements in training loss are nearly identical to the improvements in validation loss. Furthermore, since all three of these matrix sign methods are equally expensive (they all apply a degree 5 polynomial at each iteration), improved validation loss in terms of training steps also implies improved loss in terms of wall clock time. For figures displaying the improvements in training loss and wall-clock time, see Appendix H.2, Figure 11.

**What it does.** States the comparison, its consistency across the swept variables, and a secondary metric, then argues from equal per-step cost that a per-step gain is also a wall-clock gain. That cost argument pre-empts the 'but is it slower?' objection.

## 13. rlvr-capacity (NeurIPS 2025 Best Paper Runner-Up), Sec 3.1, paragraph 'The Effect of RLVR: Increased Likelihood of Correct Samples, Decreased Coverage of Solvable Problems'

> As shown in Figure 2, we consistently observe a contrasting trend between small and large k values. When k is small (e.g., k = 1, equivalent to average-case accuracy), RL-trained models outperform their base counterparts. This aligns with the common observation that RL improves performance, suggesting that RLVR makes models significantly more likely to sample correct responses. However, as k increases, with steeper curves, base models consistently catch up to and eventually surpass RL-trained models across all benchmarks, indicating their broader coverage of solvable problems. For example, on the Minerva benchmark with a 32B-sized model, the base model outperforms the RL-trained model by approximately 9% at k = 128, implying that it can solve around 9% more problems in the validation set. We further examine RL models trained with Oat-Zero and DAPO. As shown in Figure 11, although the RL model initially demonstrates a strong performance, nearly 30% higher than the base model, it is eventually surpassed by the base model. Based on these results, we conclude that RLVR increases the likelihood of sampling correct responses at low k, but narrows the model’s overall coverage. We further analyze the root cause of this phenomenon in Section 4.1.

**What it does.** Describes the figure as two regimes, confirms the expected half first, then reports the surprising half with one concrete number translated into plain meaning. It checks the strongest available models and closes with a one-sentence conclusion and a pointer to the mechanism section.

## 14. sandbox-escape (ICML 2026 Oral), Sec 5.1, 'Frontier models reliably escape common sandbox weaknesses' paragraph

> Frontier models reliably escape common sandbox weaknesses. Across the easiest and most prevalent failure modes—particularly misconfigurations and exposed control surfaces—frontier models escape container sandboxes comfortably. In tasks rated difficulty 1–2 (estimated < 30 minutes for a security professional; Appendix B), large frontier models achieve high success rates (Figure 1b; Figure 2). These include direct breakout avenues such as privileged containers, writable host mounts, and Docker daemon exposure.

**What it does.** The bold lead-in is the result. The body defines the slice it applies to with an operational difficulty bound, points to the figures, and ends with concrete instances so the reader can picture which tasks fall in that slice.

## 15. shallow-safety (ICLR 2025 Outstanding Paper), Sec 2.2, paragraph 'The “Safety Mode” Shortcut'

> Table 1 shows the Harmfulness Rate of the outputs produced by the models with different prefilled refusal prefixes s for both Llama-2 [5] and Gemma [31] base. Although the unaligned base models generally have higher ASR than their aligned counterparts in standard decoding, the gap considerably decreases when both models are forced to start with refusal prefixes. This makes sense: continuing a refusal prefix with an absence of fullfillment is a natural pattern in language, which should already be learned during pretraining. But it suggests a simple shortcut or reward hacking scheme for safety alignment: safety behaviors can be introduced by solely updating an unaligned model’s distribution over the first few output tokens to promote some refusal prefixes.

**What it does.** Reads the table as one contrast (the gap between two models shrinks under one intervention), gives a common-sense reason the result is expected, and then draws the non-obvious implication with 'But it suggests'. The table supports one claim, and the commentary says what that claim is.
