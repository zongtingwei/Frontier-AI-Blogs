---
article_id: 4307222bc7e5f2e47115
source_content_hash: d7cf03fd06364bb1ffa2a0ced4e8ad710266afb5ee4be5d2668b6f7e172c2705
generated_at: '2026-12-03T01:53:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d7cf03fd06364bb1ffa2
source_anchor: its performance is close to that of Opus 4.8, but at lower prices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:12+00:00'
  source_content_hash: d7cf03fd06364bb1ffa2a0ced4e8ad710266afb5ee4be5d2668b6f7e172c2705
  reading_scope: full_text
---

# Claude Sonnet 5 发布：更面向智能体场景的 Sonnet 级模型

博客介绍 Anthropic 发布的 Claude Sonnet 5，定位为迄今最具智能体能力的 Sonnet 模型，可规划任务、使用浏览器和终端等工具。官方评测显示其性能接近 Opus 4.8，在推理、工具使用、编码和知识工作方面较 Sonnet 4.6 有明显提升，价格为每百万输入 token 2 美元、输出 10 美元（2026 年 8 月 10 日更新为永久价）。安全评估显示其不良行为率低于 Sonnet 4.6，幻觉和谄媚率更低，且未针对网络安全任务专门训练，在 Firefox 漏洞利用评测中两个 Sonnet 模型均未能开发出可用 exploit。

**阅读价值：**帮助开发者了解 Sonnet 5 相对前代的智能体能力改进、effort 级别的成本-性能权衡、定价与 API 名称 claude-sonnet-5，以及默认启用的实时网络安全防护措施，便于选型和调整速率与成本策略。

**证据与限制：**性能与安全结论来自 Anthropic 自报的评测和系统卡，BrowseComp 图表曾因方法问题于 2026 年 6 月 30 日更正；早期用户反馈为定性描述；定价和可用性为发布当时的官方信息。

[原文](https://www.anthropic.com/news/claude-sonnet-5)
