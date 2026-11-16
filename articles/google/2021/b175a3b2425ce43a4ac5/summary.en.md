---
article_id: b175a3b2425ce43a4ac5
source_content_hash: 2ea0a7a925096fa7c614d493fb15031bbd23ee40bf72511299299fa09cdd85a7
source_summary_hash: 035c14e3e84c4c477afca5677694980a258a751470ddf75fbe4b71ce0df6ceed
generated_at: '2026-11-16T11:06:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Playing roughly 700,000 unique games in 4,000 unique worlds within
  XLand, each agent in the final generation experienced 200 billion training steps
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:27+00:00'
  input_hash: 64eb51a8f369ab56204080db0d3e948b3fcf11997aaf96f63a11bacc0847b130
---

# Generally Capable Agents Emerge from Open-Ended Play in XLand

This blog introduces DeepMind's paper "Open-Ended Learning Leads to Generally Capable Agents" and the 3D multiplayer game environment XLand. Agents use attention-based neural networks (GOAT), with training tasks dynamically generated and tuned via population based training (PBT), chained across generations. The final generation played roughly 700,000 unique games in 4,000 worlds, experiencing 200 billion training steps, showing zero-shot generalization on unseen hand-designed tasks like hide and seek and capture the flag, plus general heuristic behaviors such as experimentation and tool use.

## Practical use

Demonstrates a training framework combining open-ended task generation with generational bootstrapping, and a percentile-based evaluation method for general capability, useful for research on general RL agents.

## Evidence and limitations

Results are limited to evaluation within the XLand task space; generalization and cooperative behaviors are largely observational, the blog notes intentionality is hard to pin down, and the 30-minute fine-tuning advantage applies only to specific tasks in the paper.

[Source](https://deepmind.google/blog/generally-capable-agents-emerge-from-open-ended-play)
