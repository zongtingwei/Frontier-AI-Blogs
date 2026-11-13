---
article_id: 394ea6d17701b621eaa2
source_content_hash: 5e5d1e744a3017606bd5256130eddec814bc6a425b11967910726124c404c212
source_summary_hash: 64c67c944c1540525a107d3ca7333ac098cb76a82fa4a75af3c9fc41880f72e9
generated_at: '2026-11-13T10:50:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The basic idea is to require safety, security, and operational standards
  appropriate to a model’s
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:13+00:00'
  input_hash: ac6b1ef485a680712d0f42aa0570b34f2bcf65f3a892c441dfcca6b0c5396b5f
---

# Introducing Anthropic's Responsible Scaling Policy

The article introduces the Responsible Scaling Policy (RSP), which uses AI Safety Levels (ASL) to map a model's catastrophic risks to safety, security, and operational requirements, covering both malicious misuse and autonomous behavior contrary to the designer's intent. At the time, Claude and similar models were considered ASL-2, ASL-3 would require stronger safeguards and adversarial testing, and if capabilities outpace safeguards, training of stronger models must be paused. The policy was board-approved, but higher levels remained to be defined and refined.

## Practical use

A reference for understanding how capability thresholds, deployment gates, and training-pause conditions form a risk governance framework, and for distinguishing conducting tests from being required to satisfy test results.

## Evidence and limitations

This is an early version of a voluntary company policy with uncertainty in level assignments; ASL-4 and above were not yet defined, and the article does not demonstrate the measures suffice to eliminate catastrophic risk.

[Source](https://www.anthropic.com/news/anthropics-responsible-scaling-policy)
