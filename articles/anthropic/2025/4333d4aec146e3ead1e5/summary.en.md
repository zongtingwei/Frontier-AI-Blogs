---
article_id: 4333d4aec146e3ead1e5
source_content_hash: c7ff1c2a5b76b2352e800b1e2c598c73d4518d1e3547f9445e7c2fa574cee63a
source_summary_hash: 9d16b071fb6befe2aefc477598777ad8c388302d336979e177489cfa8bfbd037
generated_at: '2026-11-13T10:45:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We tested the models using 1,350 pairs of prompts across 9 task types
  and 150 topics.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 08c0a1e0f9bb2fb9ae14d0d25fcdc4ad9dbe1506abc07e468bfc8fea8c70ee54
---

# Measuring political bias in Claude

Anthropic describes promoting even-handed treatment of political views via system prompts and character-trait training, and released an automated paired-prompt evaluation comparing responses on opposite sides of the same topic for depth, counterargument presentation, and refusals. The evaluation covered six models, 150 topics, and 1,350 prompt pairs, with reported even-handedness scores of 95% for Opus 4.1 and 94% for Sonnet 4.5. Most grading was done by Sonnet 4.5, with spot checks of other models' grading showing broadly consistent results.

## Practical use

The public dataset and grading prompts allow researchers to reproduce the work, breaking political bias into checkable dimensions such as answer asymmetry, counterargument presentation, and refusals.

## Evidence and limitations

Results mainly apply to single-turn interactions on US political topics; model configurations and system prompts were not fully consistent, and automated grading and metric choices may affect rankings, so the results do not establish bias-free behavior across all political contexts.

[Source](https://www.anthropic.com/research/political-even-handedness)
