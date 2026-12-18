---
article_id: 49090b5da7f8294943b4
source_content_hash: 409a21e64d60390f729ec1a0229f5cbb8de573cb424510f83767d38f9ad95f2a
source_summary_hash: 2864227a89f65edb44da6a10d7cb8077e3e50f74859c72791453a44f98fdf00b
generated_at: '2026-12-18T01:59:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: fine-tuning on a curated dataset of <100 examples of those values
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:40+00:00'
  input_hash: ec408f76e639777c5989926750cb3db52dc1ce632c0cc9624389e29417628cb0
---

# Improving language model behavior by training on a curated dataset

OpenAI research showing that fine-tuning GPT-3 (125M to 175B parameters) on roughly 80 question-answer format samples expressing targeted values (40–340 words each, about 120KB total) makes model behavior better align with those values. Evaluation used human ratings, Perspective API toxicity scores, and co-occurrence metrics for gender, race, and religion; the value-conditioned models matched target behavior better, with larger models benefiting more, without harming downstream task performance. The value categories were drawn from sources including US and international human rights law, covering eight areas such as violence, health, discrimination, politics, sexual content, and terrorism.

## Practical use

Demonstrates a small-sample fine-tuning approach for adjusting model behavior, useful for researchers studying behavior customization, small-data fine-tuning, and evaluation design; the category taxonomy and evaluation methods can serve directly as a template for behavioral benchmarks.

## Evidence and limitations

The work was early-stage: experiments used only question-answer format text, and robustness to real prompt distributions, non-English languages, and other generation modalities was untested; toxicity scoring itself carries demographic biases. The authors note open questions around value design and accountability remain unresolved, and these are research findings, not current product capabilities.

[Source](https://openai.com/index/improving-language-model-behavior)
