---
article_id: 6418997d2f37f29f2c98
source_content_hash: 60e914bb7fcda32c3aa374f4ab762dfc6d14b456e13c0f7f0b614c3c2000dbe7
generated_at: '2026-12-13T12:34:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 60e914bb7fcda32c3aa3
source_anchor: on SWE-bench Pro Sonnet 5 with a Fable 5 advisor is within 10% of Fable
  5
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:29+00:00'
  source_content_hash: 60e914bb7fcda32c3aa374f4ab762dfc6d14b456e13c0f7f0b614c3c2000dbe7
  reading_scope: full_text
---

# Claude 模型选型指南：Fable、Opus、Sonnet、Haiku 的差异与选择方法

博客介绍 Claude 模型家族（Mythos/Fable、Opus、Sonnet、Haiku）各自的定位与适用场景，建议默认从最智能的模型和调整 effort level 开始，因为更强模型每任务成本可能更低。文章给出按任务难度、延迟需求、访问限制和单位经济性选择模型的四个问题，并介绍 advisor 策略：便宜模型在需要时调用更强模型检查计划，如 SWE-bench Pro 上 Sonnet 5 加 Fable 5 顾问达到 Fable 5 约 90% 的分数、价格为 63%。

**阅读价值：**帮助开发者在不同智能、速度与成本之间匹配模型：可用其四问框架判断任务选型，参考 advisor 策略降低多智能体成本，并按文中方法用真实工作负载或自建评测代替已饱和的基准测试做决策。

**证据与限制：**内容为 Anthropic 官方选型建议，模型能力描述基于其自报基准（如 GDPval-AA、Terminal-Bench 2.1）和示例数据；Mythos 仅向 Project Glasswing 下的组织开放，具体价格与产品可用性随时间变化，需以官方文档为准。

[原文](https://claude.com/resources/articles/claude-models-explained-choosing-the-best-model-for-your-use-case)
