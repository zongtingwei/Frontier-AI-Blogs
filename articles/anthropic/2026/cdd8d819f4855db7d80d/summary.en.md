---
article_id: cdd8d819f4855db7d80d
source_content_hash: 6caf233da4eb39ea1ea8a30d123be13e3bca4715447bffda0d1ef17fae53895a
source_summary_hash: a2854b36e3701e7ed1a524bf3755f88e7d80d2e27385975be49917582d35b882
generated_at: '2026-11-13T10:41:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Fable still falls back to Opus 5 for requests we consider dual-use
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:16+00:00'
  input_hash: 6e0a3f76c594704377be6db16b07a0d6c7ef164da2c57c8998870f48eccf5df8
---

# Improving Fable 5's biology safeguards

The article describes an update to Fable 5's biology safety classifier: rewriting decision rules, consulting experts, and retraining to reduce benign health, education, and clinical questions from triggering fallback to Opus 5. Official testing put the reduction in biology-related fallbacks across product surfaces at roughly 85%; requests deemed dual-use in virology, toxicology, and molecular design still fall back, and at the time the model still could not be used for professional biological research or drug development.

## Practical use

The piece helps users understand how model fallback relates to safety classifiers and offers a reference for research access governance: refining the boundaries of benign tasks while building trusted access channels for exploring high-risk capabilities.

## Evidence and limitations

The 85% figure measures the reduction in biology-related fallbacks, not an equivalent gain in accuracy or safety. The article gives no detailed test samples or false-negative metrics and acknowledges false positives will still occur.

[Source](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)
