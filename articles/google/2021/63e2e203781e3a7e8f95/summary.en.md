---
article_id: 63e2e203781e3a7e8f95
source_content_hash: 1a29e877cdc6bdf0a9e6fe24e74865477347c53e747823c6f252c5a1120e5e37
source_summary_hash: c677076e5a0715a896636a84b3a2563ee06024b4029b5bc6dbbe331d039207c1
generated_at: '2026-11-16T11:06:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: MIA achieves over 70% success rate in human-rated online interactions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:21+00:00'
  input_hash: 9ac9ed70e3f241b4ccfd9be8cf7a9e7b914025da861a0e9b5d01aa89fdb38f6c
---

# Creating Interactive Agents with Imitation Learning (MIA)

This blog introduces DeepMind's Multimodal Interactive Agent (MIA), which combines visual perception, language comprehension and production, navigation, and manipulation in the 3D Playhouse environment to interact physically and linguistically with humans. Training combines behavioural cloning with self-supervised learning, using 2.94 years of real-time human interaction data collected via language games; MIA achieved over 70% success rate in human-rated online interactions, about 75% of the human success rate as solvers. Fewer than 12 hours of interaction sufficed to learn a new object and 1 hour of demonstrations for the new verb 'to clear', and performance increased appreciably with dataset and model size.

## Practical use

Documents data collection, hierarchical-control training strategies, and few-shot adaptation results for multimodal interactive agents—useful as a reference for training and evaluating such agents.

## Evidence and limitations

Results are based on the simulated Playhouse environment and human evaluations at the time; the blog notes that open-ended behaviour poses major evaluation challenges, and feedback-based learning is deferred to future work.

[Source](https://deepmind.google/blog/creating-interactive-agents-with-imitation-learning)
