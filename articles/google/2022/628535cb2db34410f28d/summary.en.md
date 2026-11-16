---
article_id: 628535cb2db34410f28d
source_content_hash: f9cb0d3b811685fc19fb353a8453276fffb8b13e5bbbb1657e6b3860cb421def
source_summary_hash: b968907c0533cde78c57ba3ea519db7b01a6bf500bc51338b658265013394ca8
generated_at: '2026-11-16T11:06:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: works as a multi-modal, multi-task, multi-embodiment generalist policy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  input_hash: f0f4e7dc6074a2444b0f99667bf6ae3cf0fa8aaf80372262f9c7d42992254419
---

# A Generalist Agent (Gato)

This DeepMind blog post introduces Gato, a generalist agent where a single network with the same weights serves as a multi-modal, multi-task, multi-embodiment generalist policy that can play Atari games, caption images, chat, stack blocks with a real robot arm, and more, deciding from context whether to output text, joint torques, button presses, or other tokens. During training, data from different tasks and modalities are serialized into a flat token sequence and processed by a transformer similar to a large language model, with loss computed only on action and text targets; at deployment the model autoregressively samples actions token by token within a 1024-token context window.

## Practical use

Shows how language-model-style serialization can extend to cross-modal, cross-embodiment control, useful as a reference for generalist agent training and deployment pipelines; the task-coverage statistics give a sense of the model's capability range.

## Evidence and limitations

This is a brief introduction page without complete per-task performance figures or method details; the mentioned performance is the count of tasks where the pretrained model exceeds a percentage of expert score; specific numbers require the associated paper; no systematic discussion of model limitations is included.

[Source](https://deepmind.google/blog/a-generalist-agent)
