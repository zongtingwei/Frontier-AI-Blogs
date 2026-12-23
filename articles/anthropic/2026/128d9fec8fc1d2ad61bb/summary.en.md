---
article_id: 128d9fec8fc1d2ad61bb
source_content_hash: a77f57fb853afd3163cfa2710852c542b38476fc8ff89959287092fb34f91b6f
source_summary_hash: 89bc6f1b966bcc339380cb3f6988456736b4f1028522dda16d766f3120a325c6
generated_at: '2026-12-23T01:40:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We describe the main alignment interventions we use in Claude's training.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:48+00:00'
  input_hash: c01f8125da48a6d88bfbb629e628eeec079a673ec740eb3a4fb602bf9b9a7be0
---

# Anthropic's alignment training interventions

The blog describes Anthropic's interventions for aligning Claude across training stages: filtering pretraining data that could induce misaligned behavior; in SFT, using constitution-related synthetic documents, alignment demonstration transcripts, and filtered transcripts; and a two-stage RL setup where Phase 1 targets capabilities and Phase 2 targets behavior and alignment, supported by LLM graders, preference models, and behavioral rewards. Anthropic reports improvements on several alignment evaluations, while acknowledging the evaluation methods are imperfect.

## Practical use

Offers a complete view of frontier-model alignment training design, including data filtering categories, SFT data composition, RL environment quality monitoring, and reward design—useful as a reference architecture for alignment training.

## Evidence and limitations

Anthropic states this is a snapshot of current methods, not a normative guide, and interventions change across model generations; the metrics are imperfect and filtering reduces but does not eliminate misaligned behavior. Known flaws such as CoT leakage exist in training history, and effectiveness evidence comes from Anthropic's internal evaluations.

[Source](https://alignment.anthropic.com/training/interventions)
