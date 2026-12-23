---
article_id: 454ed7542563ef9c3388
source_content_hash: 871bdd8044d88cdd5f0c0f21ea5cc36350d0e7457ad257e770ad72e6598f42fa
source_summary_hash: 939a449db36fe65d0174127c871c521ba79563a8c026fc8e5e7d08bf36c2c008
generated_at: '2026-12-23T01:40:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a suite of 13 evaluations (comprising a total of 24 environments)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:41+00:00'
  input_hash: 8b94e8817d15f07ecd68fd1b4915fd5add990552c9c36ce32dfe66df68beb6dd
---

# Evaluating chain-of-thought monitorability

OpenAI proposes a framework for evaluating chain-of-thought monitorability, consisting of 13 evaluations with 24 environments, grouped into three archetypes: intervention, process, and outcome properties. The study finds that most mainstream frontier reasoning models are fairly monitorable, and that monitoring chains of thought is clearly better than monitoring only behavior and final outputs in nearly all scenarios; monitorability increases the longer a model thinks, and current frontier-scale RL training did not noticeably reduce monitorability. When deploying at low reasoning effort, a smaller model at higher reasoning effort can be used to gain monitorability at the cost of extra inference compute, which the authors call the "monitorability tax."

## Practical use

Shows how the three types of monitorability evaluations are designed and their main findings, useful for building an evaluation system for reasoning-model chain-of-thought monitoring; the "monitorability tax" and follow-up-questioning practices offer references for trading off capability against monitoring when deploying.

## Evidence and limitations

RL results come from only two training runs and are indicative only; monitorability loss at larger RL scale cannot be ruled out, pretraining-scale experiments trained each model once without accounting for training variance, and capability evaluation is limited to in-distribution tasks like math, science, and coding. The evaluations are controlled benchmarks that may suffer from insufficient realism or evaluation awareness, so results may not generalize to detecting real-world misbehavior; follow-up questioning was a preliminary experiment exploring only a few question formats.

[Source](https://openai.com/index/evaluating-chain-of-thought-monitorability)
