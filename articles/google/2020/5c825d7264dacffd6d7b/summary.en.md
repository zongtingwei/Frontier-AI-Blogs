---
article_id: 5c825d7264dacffd6d7b
source_content_hash: 11bc153d0273d12fe91bcd04bfa98778f103776f401870984d418dc074b68fa6
source_summary_hash: dccd5032a89e19d152f3aa0944bc4ae6e53d15d73156a32bc339da77fbd74132
generated_at: '2026-11-16T11:11:49+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: In total, we collected more than a year of real-time human interactions
  in this setting.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:49+00:00'
  input_hash: a086475ba3c8b8a2bf1708fd78cf24659c37c621695b656fa3df0a6884f36411
---

# Imitating Interactive Intelligence: Language and Action Agents in the Playroom

DeepMind built a randomized virtual Playroom where agents move, manipulate objects, and converse, collecting more than a year of real-time human-to-human interactions. Training combined behavioral cloning, inverse reinforcement learning to infer rewards, forward reinforcement learning, auxiliary representation learning, and interactive self-play between setters and solvers. In human evaluations, random agents succeeded about 0% of the time, behavioral cloning alone about 10–20%, and agents using the combined methods performed best.

## Practical use

The work supports research on grounded instructions, question answering, reward modeling, and human-agent evaluation, while offering a framework for generating tasks through language and diagnosing agent capabilities.

## Evidence and limitations

Evidence is limited to the simulated Playroom and human judgments; language tasks are ambiguous and lack a simple win-loss criterion. Agents still failed many tasks, and applicability to complex real-world environments was not empirically established.

[Source](https://deepmind.google/blog/imitating-interactive-intelligence)
