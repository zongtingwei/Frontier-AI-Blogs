---
article_id: eb71f165025c2507b7b7
source_content_hash: 0c3e8aaa48506917e490dc50e5212de0d6ed9d630b8751c9adb1f2c64ee4886b
generated_at: '2026-11-13T06:45:01+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: edab1a9abe9eb6
source_anchor: Our primary objective is to serve more tokens with the same hardware
validation: schema, Chinese text, exact source anchor, source version
---

# GPT‑5.6 如何兼顾前沿智能与运行效率

文章介绍 GPT‑5.6 从模型训练、推理基础设施到智能体编排层的效率优化，包括负载均衡、GPU 内核改写、推测解码与按工作负载调优。官方报告，内核相关改进使端到端服务成本降低20%，草稿模型改进使令牌生成效率提升超过15%。编排层通过按需发现工具、限制工具输出和保持历史只追加，减少上下文膨胀与重复计算，并提高提示缓存复用率。

**阅读价值：**为推理服务和智能体系统提供可参考的优化路径：同时检查硬件利用率、内核执行、上下文组织与缓存，而非仅关注模型单次生成速度。

**证据与限制：**成本与效率数据来自官方生产实践，文中未提供完整实验配置或独立复现结果；不同优化的指标口径不同，不能直接相加，也不能视为所有用户工作负载的固定收益。

[原文](https://openai.com/index/gpt-5-6-frontier-intelligence-efficiency)
