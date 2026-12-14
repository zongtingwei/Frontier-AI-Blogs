---
article_id: e91e6f80eaaceb584f23
source_content_hash: 77900f5c14a829f99c9ed307b0db9a68cc835a5818e3d0160509082c292c1bad
generated_at: '2026-12-14T12:40:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 77900f5c14a829f99c9e
source_anchor: solved 64% of problems, outperforming Claude 3 Opus which solved 38
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:57+00:00'
  source_content_hash: 77900f5c14a829f99c9ed307b0db9a68cc835a5818e3d0160509082c292c1bad
  reading_scope: full_text
---

# Claude 3.5 Sonnet 发布博客：性能基准与 Artifacts 功能介绍

博客宣布推出 Claude 3.5 Sonnet，称其在 GPQA、MMLU、HumanEval 等评测中超过竞品及 Claude 3 Opus，速度为 Opus 的两倍，定价为每百万输入 token 3 美元、输出 15 美元，上下文窗口 200K token。官方内部 agentic coding 评测中该模型解决 64% 的问题，Claude 3 Opus 为 38%。博客还介绍其视觉能力提升、Claude.ai 上的 Artifacts 预览功能，以及安全评估（红队测试维持在 ASL-2，并经 UK AISI 部署前测试）。

**阅读价值：**了解该模型当时的基准表现、定价、获取渠道（Claude.ai、API、Amazon Bedrock、Google Cloud Vertex AI）及 Artifacts 功能的设计思路，可用于对比历史模型能力与选择使用场景。

**证据与限制：**性能数据来自 Anthropic 自报及内部评测，基准结果与真实任务效果不等同；Artifacts 当时为预览功能，后续计划（3.5 Haiku/Opus、Memory 等）为当时官方表述，不代表现时状态。

[原文](https://www.anthropic.com/news/claude-3-5-sonnet)
