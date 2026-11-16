---
article_id: 99132b2fdd304df766bf
source_content_hash: c08e3cb74565972f85f2afc16682db5317e7e1949997d20077bd0a9c6dbdaf1b
source_summary_hash: 32f5429061b74cd7fbd9d07b4d1927e8136c9e7ff4d7207ba54476112f213bcb
generated_at: '2026-11-16T11:06:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a set of behavioural scenarios mined from real human interaction data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:37+00:00'
  input_hash: b4ff81ba3a0db33dd6cc50258a783c99423e39bde5c026f447536d6c2a28aafb
---

# Standardised Test Suite: A Standardised Evaluation Method for Multimodal Interactive Agents

The blog introduces DeepMind's Standardised Test Suite (STS) for evaluating agents in temporally extended, multimodal interactions. The method mines behavioural scenarios from real human interaction data; agents watch a replayed scenario, receive an instruction, and complete the interaction offline, with human raters annotating their continuations as success or failure to rank agents by success rate. The authors note that prior proxies (losses, scripted probe tasks) correlate poorly with interactive evaluation, while STS offers control and speed while aligning closely with interactive evaluation.

## Practical use

Useful for understanding how to evaluate human-facing interactive agents in a standardised way, replacing costly and slow real-time interactive evaluation; early experiments suggest annotation automation may be possible, and researchers can reuse the methodology and system design.

## Evidence and limitations

The annotation automation is only an early experimental result and not yet mature; evaluation still requires human raters, and findings are based on the blog's experiments at the time, without specific numerical results.

[Source](https://deepmind.google/blog/evaluating-multimodal-interactive-agents)
