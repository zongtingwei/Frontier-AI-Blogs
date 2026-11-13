---
article_id: c4aa44bd800790555be1
source_content_hash: 416c63da6556bd1c7af00efdba0c1435e4fc291fee993e13629017bed6ad44bf
source_summary_hash: 403b82df627e87d48040331ee6001a9967376565a1c7ae41eaf954bc451ffbc7
generated_at: '2026-11-13T10:51:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we average the residual stream of all tokens in a single Human or Assistant
  turn
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: 021d8b3d95d492982c0556b41347b76551478264fa4f600945b916075d63c1df
---

# Circuits Updates – June 2026

The research team introduces turn-averaged sparse autoencoders: averaging the residual stream across tokens in a single conversation turn before training an SAE, reducing activations to interpret and highlighting high-level behavioral features. Experiments on Qwen-2.5-7B-Instruct with LMSYS-Chat-1M, using Sonnet 4.6 as judge, found turn-averaged features achieve 74% discriminability versus 95% for per-token features, but a 77% preference in coverage ratings of complete turn descriptions.

## Practical use

Offers a research approach for reducing feature-reading burden in auditing long conversations, and highlights the trade-off between high-level semantic coverage and discriminability of specific text.

## Evidence and limitations

The authors explicitly frame the update as preliminary research communication; evaluation relies on model judges and a specific experimental setup, with detailed evidence on nested architectures and causal interventions deferred to another paper.

[Source](https://transformer-circuits.pub/2026/june-update/index.html)
