---
article_id: d7f602cae828f90de21d
source_content_hash: c2453e3beaa8bbb7b8865a4f76db791136c7d11eedfe2a238c38ac54c553e2af
source_summary_hash: 8bbcbcd8a4f7f002e08db1b735a0bea8bb147af53ac28f7e8d9b1b0dde5c16b9
generated_at: '2026-12-18T02:48:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it assumes that humans can accurately evaluate the tasks our AI systems
  are doing
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:55+00:00'
  input_hash: d951f9771d6d43aaddf3044033bab9972c7f2e8d3685c765e163026cdea5d5c4
---

# Our Approach to Alignment Research

OpenAI describes its alignment research approach, aimed at building AGI aligned with human values and intentions, using an iterative, empirical scientific route. The approach has three pillars: training models with human feedback (centered on InstructGPT and RLHF), training models to assist human evaluation (such as book summarization, WebGPT citation checking, and critical reviews that improve human detection of flaws by roughly 50%), and training AI systems to carry out alignment research itself. The post also acknowledges the approach underestimates robustness and interpretability research, and that AI-assisted evaluation may amplify the assistant's own biases.

## Practical use

Provides OpenAI's overall alignment framework at the time, concrete examples for each pillar, and openly stated limitations, useful for analyzing the design motivations and boundary conditions of the RLHF route.

## Evidence and limitations

This is an official position statement, not an experimental report; InstructGPT preference findings come from its own reporting, and that version was still not fully aligned. Much content, such as AI performing alignment research, is planning and aspiration rather than achieved results.

[Source](https://openai.com/index/our-approach-to-alignment-research)
