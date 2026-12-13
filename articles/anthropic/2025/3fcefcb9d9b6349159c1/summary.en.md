---
article_id: 3fcefcb9d9b6349159c1
source_content_hash: 8a298d1ad34a248772d6e4130f77c86198e9c2af87a55a2686b30903115502f9
source_summary_hash: 5f596935fecb1db1092c2bd1bb49e3f85e893d542f25fd3cc5872af26bc04955
generated_at: '2026-12-13T12:41:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Bloom generates targeted evaluation suites for arbitrary behavioral
  traits
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:16+00:00'
  input_hash: fe1b049f7ea50c0f31ab87ed49ca233cd79ae0d42b694462b1a253cf553c5f15
---

# Introducing Bloom: an open source tool for automated behavioral evaluations

Anthropic released Bloom, an open source tool that generates targeted evaluation suites from a single behavioral description, quantifying how often a behavior occurs through four stages: understanding, ideation, rollout, and judgment. The company reports using Bloom to produce benchmark results across 16 frontier models in a few days for four behaviors: delusional sycophancy, instruction-following long-horizon sabotage, self-preservation, and self-preference. In validation, Bloom distinguished models from baselines in nine of ten human-designed quirk behaviors, and in a comparison of 40 human-annotated transcripts, Claude Opus 4.1 as judge showed the highest Spearman correlation with human ratings (0.86).

## Practical use

It lets you quickly build a reproducible evaluation pipeline for any behavioral trait without building evaluation infrastructure yourself; seed file configuration, Inspect-compatible export, and Weights & Biases integration support large-scale experiments and citable results.

## Evidence and limitations

The metrics rely on judge-model scores, and correlation with human judgment depends on the chosen judge (Opus 4.1 was highest at the time of the research); absolute scores vary with configuration, so only relative model rankings are stable. The benchmark results are company-reported, and each model's elicitation rates should be read alongside its corresponding seed file.

[Source](https://www.anthropic.com/research/bloom)
