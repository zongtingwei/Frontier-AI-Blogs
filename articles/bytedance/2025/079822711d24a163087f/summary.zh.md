---
article_id: 079822711d24a163087f
source_content_hash: a36158ce3e634f367f2ab96586ec5497d1a867920d8d612c56436b20d7bd0028
generated_at: '2026-11-16T15:42:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a36158ce3e634f367f2a
source_anchor: a omni-modal mixture-of-experts (MoE) model with 30B parameters can
  be trained with over 2,800
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:53+00:00'
  source_content_hash: a36158ce3e634f367f2ab96586ec5497d1a867920d8d612c56436b20d7bd0028
  reading_scope: full_text
---

# VeOmni 技术报告：面向任意模态大模型训练的模型中心分布式训练框架

报告介绍 ByteDance Seed 提出的 VeOmni，一个用于训练全模态（omni-modal）LLM 的模块化训练框架。其核心是模型中心的分布式策略（distributed recipes），将模型定义与并行逻辑解耦，通过统一的 DeviceMesh 抽象和高层 ParallelPlan API，把 FSDP/HSDP、序列并行（基于 DeepSpeed-Ulysses，含通信与计算重叠的 Async-Ulysses）、专家并行（EP）组合成可组合的 n 维并行，各组件无需修改底层并行代码即可接入新模态编码器/解码器；架构采用 encoder–foundation–decoder 三段解耦设计。系统层还包含动态批处理打包、liger-kernel 与 FlashAttention 高效算子、层级重计算与激活/优化器卸载、ByteCheckpoint 分布式检查点和 meta device 初始化。实验在 8–128 GPU 上评测 Qwen2-VL 7B/72B 密集模型和基于 Qwen3-30B-A3B 的 30B MoE 全模态模型：7B 模型最长支持 192K 上下文（MFU 61.5%），72B 支持 96K（MFU 54.82%），30B MoE 模型在 128 GPU 上经 3D 并行（FSDP+SP+EP）支持 160K 上下文，摘要报告称吞吐超 2,800 tokens/sec/GPU；附录中与 TorchTitan 的文本训练对比显示 VeOmni 在多长度与并行配置下吞吐、显存效率更高，且支持 TorchTitan 出现 OOM 的长序列和 MoE 设置。

**阅读价值：**可用于了解全模态 LLM 分布式训练的工程设计与并行策略组合方式；需要构建或扩展多模态/全模态训练流水线时，可参考其并行计划 API、长序列训练方案及与 TorchTitan 的对比基准数据；框架代码在 GitHub 开源，便于复现。

**证据与限制：**数据来自报告自报吞吐与 MFU，仅在 8–128 GPU、7B–72B 模型和特定数据集上评测，MFU 定义依赖其 FLOPs 计算方式；收敛实验只展示三个模型的 loss 曲线，未报告下游任务效果对比；与 TorchTitan 的对比限于文本训练场景；发布于 2025 年 8 月，部分数字（如 2,800 tokens/sec/GPU）对应特定配置，不代表其他规模或硬件下的表现。

[原文](https://arxiv.org/pdf/2508.02317)
