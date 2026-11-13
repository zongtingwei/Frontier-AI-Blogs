---
article_id: 9674175d11a5e1500e26
source_content_hash: a0dfbe18ce155ccd95689df62a7167701f1b0c4135ce624ca01f978d3560cc6a
source_summary_hash: 41e56125d2bbc9a2ad7b29ce0175eb1b9a949c5e7aec1afa001ffb2412604721
generated_at: '2026-11-13T10:48:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The final result was a three-agent architecture—planner, generator,
  and evaluator—that produced rich full-stack applications
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: 46de93c80bdf676a95f4d569bd44c0df6d7968d5b2fba076f7f50576ec58aa28
---

# Harness design for long-running application development

The article explores separating generation from evaluation, using explicit scoring criteria and real browser testing to improve frontend design, then extending this to a full-stack framework with planning, generation, and evaluation agents collaborating. Early versions iterated on acceptance criteria per phase; for Opus 4.6 the authors removed phase splitting and moved evaluation to the end of the build. Case studies include a game maker and a browser-based music workstation that took about four hours and $124 in token cost, where evaluation feedback helped find and fix core interaction gaps.

## Practical use

Offers methods for long-task development: agreeing on acceptance criteria upfront, independent QA, real UI testing, and simplifying the harness step by step, while re-validating each component as model capabilities change.

## Evidence and limitations

Findings rest on the author's own cases and subjective quality judgments and cannot be generalized; the multi-agent setup is costly, still misses deep defects, and the music workstation did not reach professional product quality.

[Source](https://www.anthropic.com/research/harness-design-long-running-apps)
