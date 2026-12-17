---
article_id: fccc26c9358c3bee8ed5
source_content_hash: 41f5c3761c8bc58572f668e6d48171038f32fa8379ee510d9a6baa54b5899f68
generated_at: '2026-12-17T05:37:35+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 41f5c3761c8bc58572f6
source_anchor: VeOmni decouples model definition from the underlying distributed training
  code
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:34+00:00'
  source_content_hash: 41f5c3761c8bc58572f668e6d48171038f32fa8379ee510d9a6baa54b5899f68
  reading_scope: full_text
---

# VeOmni 开源全模态模型分布式训练框架

博客当时介绍并开源 PyTorch 原生框架 VeOmni，以模型为中心解耦模型代码和分布式逻辑，可组合 FSDP、HSDP、序列并行与专家并行，并提供统一多模态 API、Async-Ulysses 和 COMET 通信计算重叠。官方报告称，30B 全模态 MoE 在 128 张 GPU 上超过 2,800 tokens/sec/GPU、支持 160K 上下文；工程开发曾由一周以上缩短到一天，压缩超过 90%。

**阅读价值：**代码和论文为训练文本、图像、音频与视频模型提供实现参考，可按编码器、注意力和 MoE 层配置并行策略。官方实验还报告 7B、72B 模型分别支持 192K、96K 序列，以及三种不同架构模型的稳定收敛，便于评估长序列训练方案。

**证据与限制：**吞吐、显存、超过 TorchTitan 的对比和开发周期缩短均为团队自报，依赖特定模型、8 至 128 张 GPU 集群及训练配置，不代表任意架构都能获得相同收益。GitHub 超过 500 stars 和后续扩展计划只是发布时信息；稳定收敛实验不等于下游任务效果验证。

[原文](https://seed.bytedance.com/en/blog/bytedance-seed-open-sources-veomni-unlocking-any-modality-model-training)
