---
article_id: 087ccbb2a3b2515b41e9
source_content_hash: a5067e0b5bd5e0301daeabb392785ca4f7ce1a6cad2b3268105ce204fc6f9571
source_summary_hash: a5badaa3566bbac2ac0f0712bbb3d72bbafb8e1d94fb088070ded043d809f8e0
generated_at: '2026-11-13T15:45:20+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: They are trained or prompted to accept a (question, answer) pair as
  input.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 456a19906f9a4252bfd7195198ac3a02a5d63bc0751544f0254799521702a62f
---

# CriticGPT: Using Language Models to Help Humans Find Code Errors

The report studies how to improve human evaluation of model outputs by training CriticGPT from GPT-4-family models to take a question–answer pair and produce critiques citing specific code snippets, primarily using subtle errors deliberately inserted by contracted reviewers, a reward model trained on human preferences, and PPO optimization; force sampling beam search (FSBS) then adjusts the trade-off between issue coverage and fabricated errors. Evaluations distinguish inserted errors from naturally occurring errors already identified by humans and use blinded ratings of error detection, comprehensiveness, hallucinations, nitpicking, and overall helpfulness: on the latter dataset, CriticGPT critiques were preferred over human critiques 62.8% of the time, while human–model collaboration was more comprehensive than humans alone and fabricated fewer issues than the model alone. Among general answers initially labeled flawless and subsequently flagged by model critiques, human reassessment substantially lowered ratings for 24%, compared with 6% in a separate reassessment experiment without critiques, supporting assisted review but not directly establishing that final models trained through this process become better or safer.

## Practical use

The study offers methods for code review and RLHF annotation: use explicit reference errors to improve reviewer consistency, measure detection and fabricated issues separately, and combine inference-time search with human review to select an appropriate trade-off.

## Evidence and limitations

Evaluations mainly involved short Python snippets and did not support multi-file or repository navigation; inserted errors differ from natural errors, and the human baseline does not represent the strongest experts. False-positive rates remained substantial, an early model did not significantly help humans judge competitive-programming code correctness, the data were not released, and downstream RLHF benefits remain unverified.

[Source](https://arxiv.org/pdf/2407.00215)
