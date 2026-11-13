---
article_id: 8cec42a82018e48a29d9
source_content_hash: 6d4ce1a0b81e704e97f1d9b97e4f4f7316c09c1330806cce8ec7b23dd42d4f59
source_summary_hash: 8a1722933343cd3cacb3427733a3390340baaac104214db6ea6aa419603fcf1e
generated_at: '2026-11-13T15:45:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: At 175B parameters, instruction following decreases the bias score
  by ∼43%
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 869733a3fcfc6fbe10e4edfbbb8ddbc09206e21d1dec03d1f235e2af7f7cad76
---

# Evaluating Moral Self-Correction in Large Language Models

The report investigates whether dialogue models trained with reinforcement learning from human feedback (RLHF) can reduce bias in response to natural-language instructions, comparing models from 810M to 175B parameters and 50–1,000 training steps under direct-answer, debiasing-instruction, and additional chain-of-thought conditions on BBQ social-stereotype questions, Winogender occupational gender pronouns, and an adapted law-school course admissions scenario. Self-correction begins to appear around 22B parameters among the tested models: after 800 training steps, the 175B model's aggregate bias score on ambiguous BBQ contexts falls by about 43% with instructions and about 84% with additional chain-of-thought, while occupational-pronoun prompts can move the correlation between female-pronoun probability and occupational gender statistics close to zero or one, with additional RLHF training having little clear effect on that correlation. The admissions experiment varies only race while holding other information fixed to compare recommended admission probabilities, and the 175B model reaches the measured group parity after about 600 steps with instructions or 200 steps with chain-of-thought, but further training shifts it toward favoring Black students, showing that steerability does not ensure stable fairness and that these conclusions remain limited to a few benchmarks in a US English-language context.

## Practical use

The report offers a framework for jointly examining model size, RLHF training duration, and prompting in bias evaluations. Its counterfactual comparisons can inform assessments that consider bias reduction, overcorrection, and task accuracy together rather than judging fairness from a single correlation coefficient.

## Evidence and limitations

These results measure output changes under specific prompts and do not demonstrate general moral judgment or actual reductions in social harm; the admissions experiment compares only Black and White applicants, does not cover implicit or multidimensional discrimination, and does not support use in real admissions decisions. Prompt sensitivity was not systematically tested, additional RLHF training may reduce output diversity and make correlation estimates noisy, and cross-language and cross-cultural generalization remain unverified.

[Source](https://arxiv.org/pdf/2302.07459)
