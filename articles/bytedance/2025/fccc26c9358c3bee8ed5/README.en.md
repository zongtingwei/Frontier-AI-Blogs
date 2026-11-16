# ByteDance Seed Open-Sources VeOmni for Omni-Modal Model Training

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-14

This blog introduces VeOmni, a PyTorch-native omni-modal training framework open-sourced by ByteDance Seed in August 2025. Its core is a model-centric distributed recipe that decouples model definition from parallel logic—FSDP, HSDP, sequence parallelism (including Async-Ulysses), and expert parallelism—composed flexibly per module, with lightweight HuggingFace-style APIs for adding new modalities. Official experiments report: a 30B omni-modal MoE model reaching over 2,800 tokens/sec/GPU on 128 GPUs with up to 160K ultra-long context; sequence lengths up to 192K for a 7B multimodal model and 96K for 72B; better throughput and memory efficiency than TorchTitan for 7B–72B text models; and engineering cycles compressed from weeks to about one day (over 90% reduction). Paper and code are public; projects like UI-TARS-1.5 were trained with it.

## Practical use

Engineering and algorithm teams training multimodal or ultra-long-context LLMs can adopt its decoupled design and composable parallelism, or directly use the open-source code to build training pipelines.

## Evidence and limitations

Performance figures are vendor-reported experiments on 8–128 GPU clusters without full configuration details; actual gains depend on model architecture and cluster conditions.

[Source](https://seed.bytedance.com/en/blog/bytedance-seed-open-sources-veomni-unlocking-any-modality-model-training)
