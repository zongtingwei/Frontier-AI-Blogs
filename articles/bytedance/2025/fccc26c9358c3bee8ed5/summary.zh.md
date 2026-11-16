---
article_id: fccc26c9358c3bee8ed5
source_content_hash: 35f573ca29d243857ca35247af0ab0e9095bcdfb277ab261c40713e05b213b87
generated_at: '2026-11-16T12:48:59+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 35f573ca29d243857ca3
source_anchor: achieves over 2,800 tokens/sec/GPU on 128 GPUs, and scales seamlessly
  to support ultra-long
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:59+00:00'
  source_content_hash: 35f573ca29d243857ca35247af0ab0e9095bcdfb277ab261c40713e05b213b87
  reading_scope: full_text
---

# ByteDance Seed 开源全模态训练框架 VeOmni

博客介绍 ByteDance Seed 2025 年 8 月开源的 PyTorch 原生全模态训练框架 VeOmni。其核心是模型中心（model-centric）的分布式训练方案，将模型定义与 FSDP、HSDP、序列并行（含 Async-Ulysses）、专家并行等并行逻辑解耦，可按模块灵活组合，并提供符合 HuggingFace API 规范的轻量接口接入新模态。官方实验显示：30B 全模态 MoE 模型在 128 GPU 上达到超过 2,800 tokens/sec/GPU，支持至 160K 超长上下文；7B 多模态模型支持至 192K 序列、72B 模型支持至 96K；7B–72B 文本模型训练吞吐与显存效率优于 TorchTitan，官方称工程开发周期从数周压缩至约一天（缩短 90% 以上）。论文与代码已开源，UI-TARS-1.5 等项目当时使用该框架训练。

**阅读价值：**需要训练多模态或超长上下文大模型的工程与算法团队可参考其解耦设计与并行组合方式，直接使用开源代码搭建训练流程。

**证据与限制：**性能数据为官方在 8–128 GPU 集群上的自报实验结果，博客未提供完整实验配置细节；实际收益因模型架构与集群条件而异。

[原文](https://seed.bytedance.com/en/blog/bytedance-seed-open-sources-veomni-unlocking-any-modality-model-training)
