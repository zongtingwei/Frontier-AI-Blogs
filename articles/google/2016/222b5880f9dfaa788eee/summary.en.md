---
article_id: 222b5880f9dfaa788eee
source_content_hash: 2caf59a4032fb729723445f2be1d5db4c76d6cf0300b63d3862f820820e37a7a
source_summary_hash: 57166f889fed3776116144b3fb6e08c32c6f38dc17a2a70926b1fc3d9bc98aaf
generated_at: '2026-11-16T11:11:52+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: can learn from examples like neural networks, but they can also store
  complex data like computers
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:52+00:00'
  input_hash: 34e6562efcfbe6e6f6c38575bcf4acf53f4de31c755e1c174c7544a83fc06b44
---

# Memory and Reasoning in Differentiable Neural Computers

The blog describes a Nature study of Differentiable Neural Computers: a neural controller allocates vector memory through read and write heads, searches by content, and uses temporal links to track write order, with the whole system learned from examples through optimization. After training on random graphs, it answered London Underground traversal and shortest-path questions, performed family-tree deductions, and completed a reinforcement-learning block task; conventional neural networks in the comparisons either failed to store the information or to generalize reasoning.

## Practical use

It offers an architecture and task reference for models requiring external memory, graph question answering, route planning, and visualization of memory reads.

## Evidence and limitations

The demonstrations concern specific artificial stories, family trees, graphs, and block environments; they do not establish broad real-world reasoning or directly validate a theory of human memory.

[Source](https://deepmind.google/blog/differentiable-neural-computers)
