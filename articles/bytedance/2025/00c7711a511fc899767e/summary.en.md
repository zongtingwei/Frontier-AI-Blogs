---
article_id: 00c7711a511fc899767e
source_content_hash: 682aaa8706e30fdcb27c368c093a476e459c4485881dfb336648d32800efcd94
source_summary_hash: b3c71622cd936dacfd1f0601ad2136200d999d8d54c830c2da67c35332be6140
generated_at: '2026-12-17T05:37:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: under the same conditions of parameters and activations, UltraMem outperforms
  MoE in terms
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:25+00:00'
  input_hash: 0396d755dc48c6a45304ef03379f7385360f0a18cc971e23a25e850b614c0f7b
---

# UltraMem: An Ultra-Sparse Architecture for Reducing Memory-Access Overhead

The blog introduces ByteDance Doubao team's UltraMem. Building on PKM, it splits a single large memory layer into multiple smaller distributed layers with skip-layer connections, improves value retrieval through TDQKR, and uses IVE to expand sparse parameters implicitly. The team reports better performance than MoE at equal parameter and activation counts, 2–6 times faster inference, and cost reductions of up to 83%. At common batch sizes, memory-access cost approaches that of a Dense model with equal computation; the paper had been accepted by ICLR 2025.

## Practical use

It supports comparisons of memory access and scaling among MoE, PKM, and ultra-sparse memory networks in small-batch inference, and offers reference designs for parallel memory access, retrieval scoring, and virtual-to-physical memory mapping.

## Evidence and limitations

The speed and cost figures are team-reported results under specific experimental conditions. Performance advantages were shown mainly at 680M and 1.6B activated parameters, gains saturate as sparsity decreases, and the general speed advantage does not extend to extreme batches of tens of thousands.

[Source](https://seed.bytedance.com/en/blog/seed-research-new-ultra-sparse-architecture-reduces-inference-costs-by-up-to-83-compared-to-moe)
