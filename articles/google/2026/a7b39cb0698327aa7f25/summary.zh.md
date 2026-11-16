---
article_id: a7b39cb0698327aa7f25
source_content_hash: 4ab930f8011a5b1555fd15a2e9468ec14fcf1f3b7c598130c4cc497fa601c920
generated_at: '2026-11-16T12:53:38+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4ab930f8011a5b1555fd
source_anchor: TPU 8tx for secure and confidential inference
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:37+00:00'
  source_content_hash: 4ab930f8011a5b1555fd15a2e9468ec14fcf1f3b7c598130c4cc497fa601c920
  reading_scope: full_text
---

# 新一代 TPU：8tx 与 8i Max，面向智能体时代

博客介绍第八代 TPU 新增的两个系统：TPU 8tx 面向安全保密推理，硬件层保护使用中的数据与模型权重，配合第5代 AMD EPYC CPU，延迟比 TPU 8t 低至多2倍；TPU 8i Max 将两颗 TPU 8i 芯片封装，算力、SRAM 和 HBM 带宽翻倍，适配百万 token 级上下文与最高机架密度。同年共发布四款 TPU 系统，并宣布 TorchTPU、TPU Sync 和 XLA Serving Engine 开源。

**阅读价值：**了解 TPU 系统级模块化设计思路，以及保密计算、长上下文推理、GKE 动态切片（任务启动提速至多5倍）等具体技术方案与基准结果（InferenceX、AgentX）。

**证据与限制：**性能数据来自 Google 自述及 SemiAnalysis 第三方评测，为厂商基准结果而非用户实测；Agent Compute Engine 为新软件产品，开源状态未说明。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/tpu-8i-max-and-8tx)
