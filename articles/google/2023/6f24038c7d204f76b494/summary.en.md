---
article_id: 6f24038c7d204f76b494
source_content_hash: 36be62c46249852b2fbde6b32f5373de66558f1939028e689644dceb4af29e2b
source_summary_hash: 04b8af65557132f2492ead190d5e5c2a22a48cac9ee5a97cb3d0839ee6f8cabc
generated_at: '2026-11-16T11:12:03+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: RT-2 retained the performance on the original tasks seen in robot data
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:03+00:00'
  input_hash: dd2eb610fbdba3bfb762e0a4ff64e379628608230e8b9f378d0410651873579f
---

# RT-2 translates vision-language knowledge into robot actions

RT-2 co-fine-tunes PaLI-X or PaLM-E on web and RT-1 robotics data, represents discretized actions as text-like tokens, and predicts actions directly from camera images. RT-1 data came from 13 robots over 17 months in an office kitchen. Across more than 6,000 trials, performance in unseen scenarios reportedly rose from RT-1's 32% to 62%, emergent-skill generalization improved more than threefold over baselines, and simulated Language Table success reached 90%; a chain-of-thought variant adds a natural-language Plan step before Action tokens.

## Practical use

It provides paradigms for action tokenization, co-fine-tuning, and visually grounded planning, plus evaluation categories for symbol understanding, reasoning, human recognition, and out-of-distribution tasks.

## Evidence and limitations

Results are limited to specific models, tasks, office-kitchen data, and simulated and real-robot evaluations; they do not establish open-world generality, safety, or long-term reliability. The 90% result is simulated, and chain-of-thought ability required a specially fine-tuned variant.

[Source](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action)
