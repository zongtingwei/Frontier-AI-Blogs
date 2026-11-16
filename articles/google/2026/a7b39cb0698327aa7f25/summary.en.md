---
article_id: a7b39cb0698327aa7f25
source_content_hash: 4ab930f8011a5b1555fd15a2e9468ec14fcf1f3b7c598130c4cc497fa601c920
source_summary_hash: 48320c5f29b29a7fc8695be97c951d268e391447ef9a2d4421c0cddc03e47baa
generated_at: '2026-11-16T12:53:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: TPU 8tx for secure and confidential inference
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:43+00:00'
  input_hash: 0a5ce790572f5de471cee7a8de60db44a385af940f6eb970f071f4a6e58cd968
---

# Google's Newest TPUs: 8tx and 8i Max, Built for the Agentic Era

The blog introduces two additions to the eighth-generation TPU portfolio: TPU 8tx for secure and confidential inference, which protects in-use data and model weights at the hardware layer, paired with 5th Generation AMD EPYC CPUs and delivering up to 2x lower latency than TPU 8t; and TPU 8i Max, which combines two TPU 8i chips to double compute, SRAM, and HBM bandwidth for million-token context workloads and the highest compute density per rack. Four TPU systems ship in one year, alongside open-sourcing of TorchTPU, TPU Sync, and the XLA Serving Engine.

## Practical use

Explains Google's system-level modular TPU design approach, plus concrete technical options for confidential computing, long-context inference, and GKE dynamic slicing (up to 5x faster job startup), with benchmark results (InferenceX, AgentX).

## Evidence and limitations

Performance figures come from Google's own claims and third-party SemiAnalysis benchmarks, i.e., vendor-reported results rather than user measurements. Agent Compute Engine is introduced as new software; its open-source status is not stated.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/tpu-8i-max-and-8tx)
