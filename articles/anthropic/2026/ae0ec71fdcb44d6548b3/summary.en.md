---
article_id: ae0ec71fdcb44d6548b3
source_content_hash: e2cb69e110edba48ef517f17eeca57744d51acc54295b079025be3d3a6b44743
source_summary_hash: 899ded00d02680e2457857fa2cd3802b47987fe5df9735bde8f5c039b7e2ba66
generated_at: '2026-11-13T10:55:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The general-purpose weights are temporarily frozen.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:16+00:00'
  input_hash: 6d320b4cc5f1db5e7c29b023bcf63e78af3587a7adc98f6ba1bbd04d1b99da48
---

# An off switch for dual-use knowledge in AI models

The article introduces GRAM, a preliminary research method that adds auxiliary modules organized by knowledge category to each Transformer layer. When dual-use data is encountered, the general-purpose weights are temporarily frozen and only the corresponding module is updated, allowing relevant capabilities to be removed or retained after training. Tests on synthetic stories, mixed real text, and models from 50 million to 5 billion parameters reportedly show that removing modules performs close to pretraining data filtering without degrading general performance; the four module types yield 16 configurations, and resistance to small malicious fine-tuning recovery attempts is also close to the filtering baseline.

## Practical use

Provides a method reference for research on configurable knowledge access control, pretraining gradient routing, and comparisons with data filtering and post-training unlearning.

## Evidence and limitations

It has not been applied to Claude production models or validated at frontier scale or in production training pipelines. Evaluation mainly measures next-token prediction rather than real downstream tasks, and whether knowledge and general capabilities can be fully separated remains an open question.

[Source](https://www.anthropic.com/research/off-switch-dual-use)
