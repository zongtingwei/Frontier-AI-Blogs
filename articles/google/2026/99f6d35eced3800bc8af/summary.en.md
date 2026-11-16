---
article_id: 99f6d35eced3800bc8af
source_content_hash: ffd0b99197d4afb476c52ef470b18121b099db6a1c312330f9579f68d5208cc2
source_summary_hash: 13d4700155c67d0c47ad436d9e8179c490924601a614611145fbd7635b0c0128
generated_at: '2026-11-16T12:54:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'two distinct, purpose-built architectures for training and inference:
  TPU 8t and TPU 8i'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:03+00:00'
  input_hash: 6b1683805a2ed6da37773c679e61ae3ada67cb13771c7d153db8d739308aaacd
---

# Our Eighth Generation TPUs: Two Chips for the Agentic Era

The blog introduces Google's eighth-generation TPUs announced at Cloud Next, with two purpose-built architectures for training and inference, planned for general availability later that year. TPU 8t targets massive training: its superpod scales to 9,600 chips with 2 PB shared HBM, 121 ExaFlops per pod (nearly 3x the previous generation), near-linear scaling to a million chips via the Virgo Network and Pathways, and a target of over 97% goodput. TPU 8i targets low-latency inference: 288 GB HBM plus 384 MB on-chip SRAM, doubled ICI bandwidth to 19.2 Tb/s, up to 5x lower on-chip latency, and 80% better performance-per-dollar. Both run on Axion ARM CPU hosts, delivering up to 2x better perf/watt than Ironwood.

## Practical use

Explains the differentiated design of training- and inference-specialized TPUs with key specs, useful for evaluating hardware choices for large-scale model training and agent inference.

## Evidence and limitations

All performance and efficiency figures are Google's own reported numbers; the chips were announced as generally available later that year, and no third-party benchmarks are provided.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era)
