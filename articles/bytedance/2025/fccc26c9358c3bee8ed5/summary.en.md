---
article_id: fccc26c9358c3bee8ed5
source_content_hash: 35f573ca29d243857ca35247af0ab0e9095bcdfb277ab261c40713e05b213b87
source_summary_hash: eb7a99318308001db6148f12502432689eecc89f25ed6aa12e85e155267bae59
generated_at: '2026-11-16T12:48:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves over 2,800 tokens/sec/GPU on 128 GPUs, and scales seamlessly
  to support ultra-long
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:49:00+00:00'
  input_hash: abe9209d1603f28bee3fedaa858a7dc5701abfc1cdc8b9cfcbb64d2653f36fc5
---

# ByteDance Seed Open-Sources VeOmni for Omni-Modal Model Training

This blog introduces VeOmni, a PyTorch-native omni-modal training framework open-sourced by ByteDance Seed in August 2025. Its core is a model-centric distributed recipe that decouples model definition from parallel logic—FSDP, HSDP, sequence parallelism (including Async-Ulysses), and expert parallelism—composed flexibly per module, with lightweight HuggingFace-style APIs for adding new modalities. Official experiments report: a 30B omni-modal MoE model reaching over 2,800 tokens/sec/GPU on 128 GPUs with up to 160K ultra-long context; sequence lengths up to 192K for a 7B multimodal model and 96K for 72B; better throughput and memory efficiency than TorchTitan for 7B–72B text models; and engineering cycles compressed from weeks to about one day (over 90% reduction). Paper and code are public; projects like UI-TARS-1.5 were trained with it.

## Practical use

Engineering and algorithm teams training multimodal or ultra-long-context LLMs can adopt its decoupled design and composable parallelism, or directly use the open-source code to build training pipelines.

## Evidence and limitations

Performance figures are vendor-reported experiments on 8–128 GPU clusters without full configuration details; actual gains depend on model architecture and cluster conditions.

[Source](https://seed.bytedance.com/en/blog/bytedance-seed-open-sources-veomni-unlocking-any-modality-model-training)
