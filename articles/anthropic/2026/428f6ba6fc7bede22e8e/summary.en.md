---
article_id: 428f6ba6fc7bede22e8e
source_content_hash: 6ee2a2d89c598d468e3ad140d7e2fbcca7f66dcc7b7b0b73e0dc56f979b63939
source_summary_hash: fa3450f7001fcec56bec2b57c803f63d2c50d11b98516b77ce676e9400f00f0d
generated_at: '2026-12-14T12:42:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: simple, foundational measures of how Claude is used, which we generate
  by asking Claude specific questions about anonymized Claude.ai
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:14+00:00'
  input_hash: cee0e35ae501b06353b9e969a0721c8abbfaaf5a4c6902a4481b022a6fd6151e
---

# Anthropic Economic Index report: Economic primitives

Based on 1 million Claude.ai conversations and 1 million first-party API records from November 2025, the report introduces five 'economic primitives' metrics: task complexity, human and AI skills, use case (work/school/personal), AI autonomy, and task success rate. Key findings: Claude use remains concentrated in coding tasks, with the top 10 tasks accounting for 24% of Claude.ai conversations; augmented use on Claude.ai rebounded to 52%; US state usage is converging (Gini coefficient fell from 0.37 to 0.32), with equilibrium estimated within 2-5 years; global use remains strongly correlated with GDP per capita. After incorporating task success rates, the estimated contribution to US labor productivity growth over the next decade was revised down from 1.8 percentage points to about 1.0 percentage point annually.

## Practical use

Provides directly usable data and classification methods for studying AI's effects on labor markets and productivity; the 'effective AI coverage' and success-rate-based occupational exposure analyses can be used to assess how much different occupations are affected by AI, with the data published on Hugging Face for external researchers.

## Evidence and limitations

Data come only from a one-week sample (November 13-20, 2025) of Claude users, reflecting model capabilities at the time (before Opus 4.5's release) and Anthropic's user base, not all AI use. The primitives are classified by Claude itself with only directional validation, the US convergence estimate rests on just three months of data with high uncertainty, and productivity and occupational impact figures are inferences from usage patterns, not causal evidence or actual substitution rates.

[Source](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report)
