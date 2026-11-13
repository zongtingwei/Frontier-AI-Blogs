---
article_id: 2a29aeea4b515975f824
source_content_hash: 7aef806929dadd7225b4f92ffeccc4785d511350aaff3ebdf74445f85a6d3168
generated_at: '2026-11-13T15:08:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7aef806929dadd7225b4
source_anchor: Models trained with reinforcement learning from human feedback become
  increasingly difficult to red team
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:45+00:00'
  source_content_hash: 7aef806929dadd7225b4f92ffeccc4785d511350aaff3ebdf74445f85a6d3168
---

# Anthropic 报告：通过红队测试语言模型以减少危害

该报告总结 Anthropic 2022 年的红队测试研究：请参与者与不同规模（2.7B、13B、52B 参数）及不同安全干预方式的模型交互，诱导其产生冒犯、有害输出，共收集约 40,000 条攻击数据并公开于 hh-rlhf 仓库。研究将攻击聚类为错误信息、暴力、歧视性请求等主题，红队员对错误信息类攻击的成功评分高于数字盗版类。报告比较了四种模型类型（Plain LM、Prompted LM、拒绝采样、RLHF），发现使用红队数据的两种技术产生的有害输出更少；随模型规模扩大，RLHF 模型越来越难被红队攻破，而其他安全技术变化不大。报告还指出社区缺乏红队测试的共同规范，呼吁建立通用标准。

**阅读价值：**可用于了解 2022 年红队测试的流程设计、攻击主题分类方法，以及拒绝采样与 RLHF 在降低有害输出上的对比证据；公开的约 4 万条攻击数据集可复用于安全评测研究。

**证据与限制：**结果基于当时 Anthropic 自有的模型、攻击者群体与伤害评分方式，攻击成功率由红队员自评；结论反映 2022 年报告时的状态，不一定适用于此后其他模型或部署场景。

[原文](https://assets.claude.com/82564d4ec2451b2eed2e0796b7c658fc989f0c1a.pdf)
