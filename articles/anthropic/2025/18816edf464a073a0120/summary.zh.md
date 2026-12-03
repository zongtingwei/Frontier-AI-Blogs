---
article_id: 18816edf464a073a0120
source_content_hash: 7812c7d3d92f03a2f39d086bac011ed8e941945779388b3319bff9ca5c9686c4
generated_at: '2026-12-03T01:53:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7812c7d3d92f03a2f39d
source_anchor: Sonnet 4.5 now leads at 61.4%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:44+00:00'
  source_content_hash: 7812c7d3d92f03a2f39d086bac011ed8e941945779388b3319bff9ca5c9686c4
  reading_scope: full_text
---

# Anthropic 发布 Claude Sonnet 4.5：主打编码、智能体与计算机使用能力

博客介绍 Claude Sonnet 4.5 在 SWE-bench Verified 达 77.2%（10 次平均、200K 思考预算），高算力配置达 82.0%；OSWorld 计算机任务基准达 61.4%，官方称观察到其在复杂多步任务上可保持专注超过 30 小时。同时发布 Claude Code 检查点与 VS Code 扩展、API 的上下文编辑与记忆工具，并推出基于 Claude Code 基础设施的 Claude Agent SDK。模型以 ASL-3 保护级别发布，配备针对 CBRN 相关输入输出的分类器，官方称其为此前对齐程度最高的前沿模型。

**阅读价值：**开发者可了解该模型在各基准的具体成绩与评测配置，以及 API 定价（每百万 token $3/$15）；构建智能体的团队可参考 Agent SDK 与上下文管理功能的用途说明。

**证据与限制：**基准成绩与“最对齐”结论来自 Anthropic 自报，部分竞品分数引自 OpenAI 与 Google 公开发布；OSWorld、长时任务时长等为官方实验或观察数据，SWE-bench 主分数使用了特定提示补充。

[原文](https://www.anthropic.com/news/claude-sonnet-4-5)
