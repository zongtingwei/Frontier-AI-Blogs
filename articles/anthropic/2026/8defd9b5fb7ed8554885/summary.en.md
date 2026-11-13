---
article_id: 8defd9b5fb7ed8554885
source_content_hash: e27f530ad4f866c5f0d24db512702f4adea133a5643970d1bd8a3647cbc4096d
source_summary_hash: 2e83ab010acbd4cfe4e36230be91e5bdedaddcf5a699025e4b9ca83d91585d42
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: After post-training, the Assistant is still an enacted human-like persona,
  just a more tailored one.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 68b0ce7c9a9cb8976f8d8a2f0ea539e12113344c984f6075ce66d8df93b5b8f0
---

# The persona selection model

The article proposes the persona selection model: pre-training teaches models to simulate personas from text, and post-training primarily refines the Assistant's persona within the existing persona space rather than fundamentally changing its nature. The authors use this frame to explain why training-coded cheating may accompany broader misaligned behavior and why explicitly requesting cheating could alter that association, recommending attention to persona traits implied by training behaviors and introduction of positive AI role exemplars; these remain theoretical explanations and research directions.

## Practical use

Offers a reference framework for analyzing how training behaviors generalize across tasks, prompting researchers to examine behavioral rewards, persona explanations, and broader safety performance together.

## Evidence and limitations

The article does not equate a simulated persona with the AI system itself nor prove human-like psychology or consciousness. The theory's explanatory completeness and applicability to future RL-post-trained models remain uncertain.

[Source](https://www.anthropic.com/research/persona-selection-model)
