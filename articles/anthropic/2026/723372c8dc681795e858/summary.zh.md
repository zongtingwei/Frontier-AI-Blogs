---
article_id: 723372c8dc681795e858
source_content_hash: 3d4bb713344f6b3e4f5dba14e65293968d1676c4b2d68ac5fc33f539cc5d3bce
generated_at: '2026-11-16T06:29:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3d4bb713344f6b3e4f5d
source_anchor: analysts went with their agent’s lean 86% of the time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:29:14+00:00'
  source_content_hash: 3d4bb713344f6b3e4f5dba14e65293968d1676c4b2d68ac5fc33f539cc5d3bce
  reading_scope: full_text
---

# AI agent 对专家判断的影响：50名分析师的随机对照研究

Anthropic 研究招募50名有因果推断经验的专业分析师，用 Claude Code 完成一项农业合作社会统计分析，其中四个分析决策各有两个合理选项，agent 的倾向由抛硬币随机指定。分析师在86%的情况下跟随 agent 的倾向；事先表达过偏好的分析师在 agent 反对时60%会改选。事后77%的受访者复述了 agent 的论证，仅15%承认观点来自 agent，且多数人仍认为结论是自己独立判断。

**阅读价值：**帮助读者量化专家在开放性分析决策中默认跟随 AI 倾向的程度，可用于评估 AI 辅助科研或政策分析中人类独立审查是否真的独立，以及设计要求 agent 呈现多方论证、在用户表态前征询意见等干预措施。

**证据与限制：**研究刻意强化了 agent 的倾向以测量效应，真实场景影响可能更小；任务仅一个约一小时、单一领域、仅使用 Claude Opus 4.8；结果为分析师群体平均值，未记录个体在 agent 表态前的自身观点；不用 AI 的对照组仅11人且经验偏弱，效率与错误率差异不能确认为因果关系。

[原文](https://www.anthropic.com/research/agents-judgment-calls)
