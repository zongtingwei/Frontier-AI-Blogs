---
article_id: fbe3321003c6dd4770aa
source_content_hash: f8e5306252d998da8f83098aeb390b5e13a8bdd8378347d28b571d146b02dd20
generated_at: '2026-12-17T05:37:32+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f8e5306252d998da8f83
source_anchor: The model adopts the MoE architecture, with a total parameter of 200B
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:31+00:00'
  source_content_hash: f8e5306252d998da8f83098aeb390b5e13a8bdd8378347d28b571d146b02dd20
  reading_scope: full_text
---

# Seed-Thinking-v1.5 推理模型的数据、强化学习与训练系统

Seed-Thinking-v1.5 是总参数200B、激活20B的 MoE 推理模型，采用可验证与非可验证数据、双轨奖励模型，以及 SFT 和 RL 两阶段训练。团队还介绍 HybridFlow、流式推理系统和三层并行架构，并构建 BeyondAIME 以区分高难度数学能力。官方列出 AIME 2024 得分86.7、Codeforces pass@8 为55.0%、GPQA 为77.3%，称人工评价较 DeepSeek R1 高8%、单位推理成本低50%。

**阅读价值：**可用于参考可验证数据清洗、非可验证任务偏好训练、长思维链 SFT、强化学习稳定性及 MoE 分布式训练系统的设计。

**证据与限制：**指标、成本、训练提速3倍和验证器训练／测试准确率超过99%均来自团队报告，缺少统一第三方复现；当时 API 计划4月17日起测试、BeyondAIME 将公开，不应写成长期可用。

[原文](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed)
