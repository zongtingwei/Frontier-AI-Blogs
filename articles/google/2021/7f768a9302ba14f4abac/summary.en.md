---
article_id: 7f768a9302ba14f4abac
source_content_hash: d1cae76978b20a20a2b90cbeb57059504b7227fded349090f3bb4da382cadb61
source_summary_hash: a297d1c437fc1f050e6bbd011e4422d73716eea142235366f6e6b3188719640d
generated_at: '2026-11-16T11:21:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We can build a single model that is “sparsely” activated, which means
  only small pathways
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:03+00:00'
  input_hash: 409c2071e14a0f82021731b9f187b1a2014b2a41f6537388a10c85fb30839098
---

# Pathways: A Next-Generation AI Architecture Combining Multitasking, Multimodality and Sparse Activation

The blog introduced the Pathways architecture that Google was developing at the time, aiming to let a single model reuse and combine existing skills across many tasks while understanding visual, audio, language and more abstract data. Its design emphasized dynamically activating relevant parts of the network for each task to expand capabilities and reduce computational energy use; Google cited GShard and Switch Transformer as maintaining the accuracy of dense models while consuming less than one-tenth of the energy expected for similarly sized dense models.

## Practical use

Useful for organizing three directions in general-purpose model design: knowledge transfer across tasks, shared concepts across modalities, and computational cost control through sparse routing.

## Evidence and limitations

The combined capabilities of Pathways were primarily an architectural vision, with no evaluation of a complete system provided in the article. The energy figures were official claims about two existing models and should not be treated as measured results for Pathways.

[Source](https://blog.google/innovation-and-ai/products/introducing-pathways-next-generation-ai-architecture)
