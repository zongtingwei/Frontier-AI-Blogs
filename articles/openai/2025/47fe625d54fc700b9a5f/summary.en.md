---
article_id: 47fe625d54fc700b9a5f
source_content_hash: 3cd1bb90762baaf643e56ed80a254ee9012645eeb0fbb5a0b54dedb2a8acd21e
source_summary_hash: f178bd468dddaa6d701a2d7154e77cea704f55924a0a598c27bab7e41c88b7ce
generated_at: '2026-12-13T13:06:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We find that across a variety of attacks, increased inference-time
  compute leads to improved robustness
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:04+00:00'
  input_hash: 482f27680bd39134da2ddff06c162b98085288aa467753718dcb3b1f053a3aab
---

# Trading Inference-Time Compute for Adversarial Robustness

This report experimentally examines how increasing inference-time compute affects the adversarial robustness of OpenAI's o1-preview and o1-mini reasoning models, with no adversarial training and no hints to the models about attack nature—only higher reasoning effort. Tasks included math (two-digit addition, multiplication, MATH, with attack goals of making the model output 42, the correct answer plus 1, or times 7), StrongREJECT and Misuse Prompts jailbreaks, internal rule-following (RF), the AdvSimpleQA web prompt-injection task adapted from SimpleQA, and adversarial image classification such as ImageNet-A and Attack-Bard. Attacks included many-shot jailbreaking, adaptive language model programming (LMP) attacks, soft-token white-box attacks, human red-teaming, and adversarial multimodal inputs. Key findings: on well-defined "unambiguous" tasks, attack success rates trend toward zero as inference compute grows—for example, many-shot attack success on math tasks drops near zero, AdvSimpleQA prompt injection succeeds at zero rate in most settings, and StrongREJECT's goodness@0.1 improves nearly monotonically; red-team testing by 40 people showed the lowest compute tier needed an average of 11 attempts to succeed versus 22.6 at the highest tier. The report also introduces new attacks on reasoning models: a "Think Less" attack that induces less reasoning (effective on o1-mini but less so on o1-preview) and "nerd sniping" that traps models in inefficient thinking loops—samples in the top 5% of actual compute used showed higher attack success rates. On ambiguous tasks like Misuse Prompts, attackers exploited policy wording gaps and success did not decline with more compute, which the authors attribute to misalignment between the StrongREJECT grader and the defender's policies.

## Practical use

Useful for understanding the empirical role and limits of inference-time compute in LLM security: which tasks (unambiguous rules, math, prompt injection, adversarial images) benefit from more reasoning compute and which (ambiguous misuse prompts) do not. The proposed Think Less and nerd sniping attacks and observable monitoring ideas (e.g., flagging unusually little reasoning compute) inform reasoning-model defenses, and the soft-token attack pipeline and red-team design (blind testing, randomization, rotation) are reusable in security evaluation.

## Evidence and limitations

Conclusions rest on only two models (o1-preview and o1-mini) and a limited compute range; the authors call the work preliminary and not a foolproof solution. Unambiguous tasks were largely artificial while real ambiguous tasks gave mixed results; soft tokens are an unrealistic attack model (API users cannot control embeddings), and fully unconstrained soft tokens can push success rates near 1; the report does not cover the first three conditions of model context parsing, safety spec definition, and application spec; attack success rates are sampling estimates with some low-compute tiers undersampled (gray areas in figures); "nerd sniping" is only a preliminary observation and hypothesis.

[Source](https://arxiv.org/pdf/2501.18841)
