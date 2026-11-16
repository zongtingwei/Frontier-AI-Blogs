---
article_id: 4ec85c134f0a5e4f2b15
source_content_hash: 40e44a14e1791baeac9654b3744205d5a49109899a01750f9e2a5f67945fd5c3
source_summary_hash: 9bfa4205b8853db2aa57123514e7362481b0bde923cb655b782fcb6d8e65b596
generated_at: '2026-11-16T12:53:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: scales up to 9,216 liquid cooled chips linked with breakthrough Inter-Chip
  Interconnect
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:45+00:00'
  input_hash: 8bc1e99fb6f8ae533646003b1bd2998b941fc236eb5e38f9e677a1bb4aea2f7e
---

# Ironwood: The First Google TPU for the Age of Inference

The blog introduces Ironwood, Google's seventh-generation TPU announced at Cloud Next 25 and the first designed specifically for inference. A pod scales to 9,216 liquid-cooled chips with 42.5 Exaflops of FP8 compute at pod scale and 4,614 TFLOPs peak per chip; each chip has 192 GB HBM, 7.37 TB/s memory bandwidth, and 1.2 TBps bidirectional ICI bandwidth. Perf/watt is 2x Trillium and nearly 30x better than the first 2018 Cloud TPU, with the Pathways software stack enabling large-scale distributed computing.

## Practical use

Provides key specifications of an inference-oriented AI accelerator—chip scale, memory and interconnect bandwidth, and efficiency figures—useful for comparing AI infrastructure options.

## Evidence and limitations

Performance and efficiency figures are Google's own reported numbers; the blog notes FP8 peak for v4/v5p was emulated rather than natively supported, and availability was stated as later that year.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/ironwood-tpu-age-of-inference)
