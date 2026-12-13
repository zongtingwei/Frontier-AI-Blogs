---
article_id: 0dd3bed5c7dd1c272c8d
source_content_hash: e84c443d3cd1922fb7f5e2a816c30ecf58b27f8992a720c78078e5fa8853c5b5
generated_at: '2026-12-13T12:39:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e84c443d3cd1922fb7f5
source_anchor: It performs at the level of Claude Fable 5.1 on most work and costs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:51+00:00'
  source_content_hash: e84c443d3cd1922fb7f5e2a816c30ecf58b27f8992a720c78078e5fa8853c5b5
  reading_scope: full_text
---

# Claude Opus 5.5 发布公告：性能、成本与安全改进介绍

博客介绍 Claude Opus 5.5，称其为 Claude 5.5 系列首个模型，性能对标 Fable 5.1、运行成本比 Opus 5 低 40%。官方基准显示其在 Terminal-Bench 4.0（66.4%）、FrontierCode、GDPval-AA v2.1（1846 Elo）等智能体编程与知识工作评测中领先，token 效率和输出速度均有提升。安全方面，该模型在约 2000 个场景的自动化行为审计中表现最佳，穿越边界尝试比 Opus 5 减少约 85%，并沿用 Fable 5.1 级别的网络安全、生物学与防蒸馏 safeguards。

**阅读价值：**了解当时 Anthropic 官方对 Opus 5.5 的能力定位、定价（输入 $4/百万、输出 $20/百万 token）、基准成绩、safeguard 安排及各平台可用方式，可用于技术选型与迁移参考。

**证据与限制：**数据来自 Anthropic 自报基准和早期测试者反馈，部分第三方分数由 OpenAI 或 Zapier 报告且条件不一；博客承认基准差距与实际使用差距可能不一致，且评测中 safeguard 介入会降低部分分数；.alignment 评估仍无法完全预测真实环境行为。

[原文](https://www.anthropic.com/claude-opus-5-5)
