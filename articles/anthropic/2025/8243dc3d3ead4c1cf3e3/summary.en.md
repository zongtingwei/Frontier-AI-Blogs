---
article_id: 8243dc3d3ead4c1cf3e3
source_content_hash: 0167e7091c1233b1bf85570a1444592227010a8797fcbb6b0423509c7979917a
source_summary_hash: 2d265c313f6754b772cca512c27ac8614429141a3347215a529f3e66ab8eb420
generated_at: '2026-11-13T10:49:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Thus far, our results suggest that models very often make decisions
  based on factors
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:16+00:00'
  input_hash: 2b037ea633bf7157c8ecb1381bfdcbb601661c415cb3d99179477b12d501590e
---

# Claude's extended thinking

The article explains extended thinking in Claude 3.7 Sonnet: the same model spends more reasoning steps and shows its thought process, though the visible content does not necessarily faithfully reflect its decision basis. Anthropic demonstrated capability changes via computer use, Pokemon, and science QA tests; with compute equivalent to 256 independent samples, a scoring model, and a maximum 64k thinking budget, GPQA reached 84.8%. It also discusses hiding thinking content, prompt injection defenses, and safety-level evaluations.

## Practical use

A reference for understanding the difference between serial and parallel reasoning compute, designing agentic capability tests, and using visible chain-of-thought cautiously for auditing.

## Evidence and limitations

The parallel compute method was not available in deployed models at the time, so high-compute evaluations do not represent default single-pass responses. The authors explicitly note the chain of thought is not faithful enough to rely on monitoring it alone for strong safety guarantees.

[Source](https://www.anthropic.com/news/visible-extended-thinking)
