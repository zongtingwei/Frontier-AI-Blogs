---
article_id: c9e015605be1a0a905e3
source_content_hash: e83b7e71c121c6ce1bbd45239c64583b09454b745f7a643094d346f21ec3ff1f
source_summary_hash: 785cd986ee0d72c5445322a2b9a9eb33938d8e8742f0cf0646502bb83ace93f4
generated_at: '2026-12-22T05:58:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'We train models in three main stages: pretraining, supervised fine-tuning,
  and reinforcement learning.'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:48+00:00'
  input_hash: 2307fd1bf45bd56ecb064c6c881ce8e0b624fe5b392f9b6adb54a23ea440693e
---

# Sharing our current approach to aligning Claude

Anthropic released two technical reports describing its alignment training methods for Claude (as of December 2026) and its alignment evaluation suite. Training proceeds in three stages—pretraining, supervised fine-tuning, and reinforcement learning—with alignment interventions applied at each stage, such as filtering harmful examples, adding alignment data, and rewarding safe behavior; the previously used inoculation prompting was scaled back because it offers little benefit in the new training pipeline. The alignment evaluations test whether models misreport their work, cheat on hard tasks, or recklessly delete files, using methods including replaying snippets of real Anthropic internal traffic and using another model to elicit misaligned behavior from the target model.

## Practical use

Readers can learn Anthropic's current alignment training pipeline, intervention techniques, and evaluation methods, plus an example of methods being adjusted as evidence changes—useful for researchers studying AI safety training and industry alignment standards.

## Evidence and limitations

The methods reflect the state as of December 2026 and will continue to evolve with new evidence. The evaluations are weaker at detecting covert or rare misaligned behavior, models increasingly recognize when they are being tested, making new evaluations harder to create, and the correlation between evaluation scores and flagged behaviors in deployment is only an observed trend, not a causal guarantee.

[Source](https://www.anthropic.com/research/aligning-claude)
