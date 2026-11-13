---
article_id: 4d5e87f558b04761562c
source_content_hash: 9e122bfcffdedca3cc0f651b2f7f3d723b4a428eb117d348020c62bbaaad1713
source_summary_hash: 46609bfe2b99265b0da4ad56fafd1b001d390ba60495cb6e73846e0a82d9fc85
generated_at: '2026-11-13T10:51:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We find that the capability for moral self-correction emerges at 22B
  model parameters,
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:22+00:00'
  input_hash: ad12979a013d2ba4e54faade263f951d6c3aa45cd35282de45571cd3ac12b8e1
---

# The Capacity for Moral Self-Correction in Large Language Models

This research summary examines whether RLHF-trained language models can avoid harmful outputs when instructed to, reporting three sets of experiments supporting this moral self-correction capacity. The authors report that the capability emerges at 22B parameters and generally grows with model scale and RLHF training, speculating it relies on instruction-following ability and learning of normative concepts like stereotypes, bias, and discrimination.

## Practical use

Offers a research reference for reducing specific harmful outputs via explicit behavioral instructions, and highlights how model scale and post-training affect instruction effectiveness.

## Evidence and limitations

Only the abstract is available, lacking experimental details and effect sizes. The 22B-parameter observation applies to the studied models, not a universal threshold, and does not prove human-like moral understanding or general safety.

[Source](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models)
