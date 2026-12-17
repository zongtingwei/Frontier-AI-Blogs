---
article_id: fccc26c9358c3bee8ed5
source_content_hash: 41f5c3761c8bc58572f668e6d48171038f32fa8379ee510d9a6baa54b5899f68
source_summary_hash: 50e2594cd25d07c41eecb4867a5e6d7b6c2c961b4d5f2c2b842681e431242daf
generated_at: '2026-12-17T05:37:35+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: VeOmni decouples model definition from the underlying distributed training
  code
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:35+00:00'
  input_hash: d2f8a25d083a4e24f1f8c58cb7a69ce63cab7211606c5c608cf70180e89216ac
---

# VeOmni Open-Source Framework for Distributed Omni-Modal Model Training

The blog introduced and open-sourced VeOmni, a PyTorch-native framework whose model-centric design decoupled model code from distributed logic. It composed FSDP, HSDP, sequence parallelism, and expert parallelism and provided unified multimodal APIs, Async-Ulysses, and COMET communication-computation overlap. The team reported over 2,800 tokens/sec/GPU on 128 GPUs and 160K-context support for a 30B omni-modal MoE, and said engineering work that previously took more than a week could be completed in one day, a reduction exceeding 90%.

## Practical use

The paper and code offered implementation references for training text, image, audio, and video models, with parallel strategies configurable for encoders, attention, and MoE layers. The team also reported sequence support of 192K and 96K for 7B and 72B models and stable convergence for three distinct architectures, providing evidence for evaluating long-sequence training designs.

## Evidence and limitations

Throughput, memory results, comparisons favoring VeOmni over TorchTitan, and development-time reductions were self-reported and depended on specific models, clusters of 8 to 128 GPUs, and training configurations. The 500-plus GitHub stars and expansion plans reflected the release period, while stable training convergence did not establish downstream task quality.

[Source](https://seed.bytedance.com/en/blog/bytedance-seed-open-sources-veomni-unlocking-any-modality-model-training)
