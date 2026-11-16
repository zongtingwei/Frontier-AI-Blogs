---
article_id: e68246067eeddf6e1d69
source_content_hash: b868c175077e927c9baa096a38cd3362855c1ca8df509c84698d1d0356db5447
source_summary_hash: 860185b2498b75c0f2678fba2d0cda4594d7e69c64163ab863d61e63eb824652
generated_at: '2026-11-16T06:35:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Future Claude models will generate text that contains a watermark.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:34+00:00'
  input_hash: e09ddc0d2caf2234fcc7dc11044b4c91865f3e32a5f99baeac9dd084f4cda0be
---

# How Claude's text watermark works

Future Claude models will embed watermarks in generated text to help judge the likelihood that Claude was involved in writing it, in line with the EU AI Act. The method builds on SynthID-Text, published by Google DeepMind in Nature in 2024, which changes the source of randomness only when multiple candidate tokens are equally plausible, producing a detectable pattern via a secret key. Anthropic states the watermark does not affect output quality or price and contains no user identity information, notes watermarks are sparser in code and factual passages, and is launching a private preview of a detection API for qualified organizations such as regulators, media, and researchers.

## Practical use

Helps readers understand how the watermark is embedded, which text types have sparse watermarks (factual statements, proofreading, code), who can access the detection API, and its limits (a full rewrite can remove it).

## Evidence and limitations

This is Anthropic's own description, with effectiveness and quality impact based on its internal tests and the Google DeepMind paper. The watermark can only estimate the likelihood of Claude's involvement—it cannot confirm human writing or distinguish other AI, detection is unreliable on small samples, and the API is limited at launch to qualified organizations required by EU rules.

[Source](https://www.anthropic.com/news/claude-text-watermark)
