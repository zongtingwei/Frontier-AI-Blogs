---
article_id: 6a8abfc6c22ed27d7945
source_content_hash: 6c87d87c8ca74c26c1b6d042ecf8f74c9bbf81540e372409dcce867d52f03ce1
source_summary_hash: f813d22a60e10a8148d75b44002c6aef9515b85a2dc3d71afcf46dfbbd4a63e5
generated_at: '2026-11-13T10:49:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Bloom is an agentic framework for generating targeted evaluations for
  researcher-specified behavioral traits.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 101907ac52222e1f1aaaffe09d4b5c41c37c4a09f0f96521f9c29e6e6b60ace4
---

# Bloom: an open source tool for automated behavioral evaluations

The article introduces the open-source Bloom framework, which generates scenarios for researcher-specified behaviors across four stages—understanding, ideation, interactive rollout, and judging—and quantifies their frequency and severity, releasing a benchmark over 16 models and four behavior categories. In official experiments it distinguished nine of ten artificially induced behaviors from baselines, and on 40 human-annotated transcripts Opus 4.1's judge scores correlated with human scores at a Spearman coefficient of 0.86. The article analyzes how configuration affects results and requires seed configurations to be reported alongside metrics.

## Practical use

Useful as a reference for turning discovered sycophancy, bias, or sabotage behaviors into batch evaluations, and for checking conclusion stability via ablations over judge models, scenario diversity, and interaction length.

## Evidence and limitations

Elicitation rates depend on scenario distribution and evaluation configuration and do not represent real deployment rates; user and tool responses are simulated, and the tool is weak at verifying objective correctness such as code execution. Human calibration used only 40 transcripts, and prompts were optimized against some Claude models.

[Source](https://alignment.anthropic.com/2025/bloom-auto-evals)
