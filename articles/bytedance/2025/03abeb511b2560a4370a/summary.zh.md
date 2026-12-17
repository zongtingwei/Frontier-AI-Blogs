---
article_id: 03abeb511b2560a4370a
source_content_hash: b82d73e001ecf5b2ca23ec0f83b0fbbd3dc2eb0ea5eac798b47516108d87839c
generated_at: '2026-12-16T12:53:53+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b82d73e001ecf5b2ca23
source_anchor: Seed1.6 models demonstrated competitive performance across diverse
  benchmarks.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:52+00:00'
  source_content_hash: b82d73e001ecf5b2ca23ec0f83b0fbbd3dc2eb0ea5eac798b47516108d87839c
  reading_scope: full_text
---

# Seed1.6 的多模态训练与自适应推理技术

博客介绍 Seed1.6 系列：稀疏 MoE 预训练采用23B激活、230B总参数，经文本、多模态混合和长上下文训练支持256K窗口。后训练形成 Seed1.6-Thinking 与 Adaptive CoT，后者通过强化学习奖励在 FullCoT、NoCoT、AdaCoT 间控制思考；并行解码使 BeyondAIME 提高8分。团队还报告高考和 JEE Advanced 泛化测试，高清图文输入使科学类总分由648升至676。

**阅读价值：**可用于研究多模态持续预训练、RFT/RL 后训练、按难度触发 CoT 及并行解码的组合方式，并参考其高考人工复核和 JEE 多次采样的评测设计。

**证据与限制：**多数结果由 Seed 团队测试或提供，部分外部模型数据来自其他报告，不能视为统一独立复测。高考使用网上非官方材料且模糊图像影响化学、生物；所有模型被假设英语听力满分，DeepSeek R1 仅接收文本。

[原文](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)
