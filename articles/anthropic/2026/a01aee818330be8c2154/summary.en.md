---
article_id: a01aee818330be8c2154
source_content_hash: e40226ec97fd15511d524ab775b815a620cadf689c3b9e3e1c1d900b6c050fea
source_summary_hash: 818455eeb4e64205d049a2e1f53753ca6abd0829bb5b68c63a68560d5040196c
generated_at: '2026-12-06T00:41:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: In practice, any limit may need a few metrics together, as well as
  independent evaluators
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-06T00:47:58+00:00'
  input_hash: 33643792547ca4a9b5bd1749786f6218172bf9958215877eeca46d86f7cb78e4
---

# Combining capability and safety metrics to pace frontier AI development

The blog publishes Anthropic’s pretraining loss curves, noting that loss predicts capabilities after pretraining but does not adequately capture reinforcement learning gains, is sensitive to training choices, and could push labs toward more reinforcement learning if used alone to set limits. Anthropic reports nearly identical pretraining losses for Claude 3.5, 3.6, and 3.7 Sonnet, despite respective scores of 130, 133, and 140 on its internal aggregate capability index, AECI. The authors recommend combining post-training capabilities, monitoring evasion capabilities, the extent of AI acceleration of research and development, and human involvement, alongside audits by independent evaluators.

## Practical use

The article offers guidance for designing model capability assessments and mechanisms to pace development: track capability changes from both pretraining and reinforcement learning, and include monitoring evasion tests, evaluator access to internal research and development models, and independent audits.

## Evidence and limitations

The two labs’ loss values use different datasets and units and cannot be directly compared; AECI also compares Claude’s best internal configurations with OpenAI’s public configurations, while aggregate benchmarks risk saturation and manipulation. The suggestion that more pretraining may be safer than more reinforcement learning rests only on preliminary, indirect evidence: the experiments were not strictly controlled, and evaluation awareness may affect results, so they do not establish causality.

[Source](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
