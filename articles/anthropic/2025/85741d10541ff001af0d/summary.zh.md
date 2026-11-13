---
article_id: 85741d10541ff001af0d
source_content_hash: f23a3d039453ebbd65bbd58f7828602fe241a7c0b063df7498e130e4512d6d95
generated_at: '2026-11-13T07:25:45+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1b2f9bb717d244
source_anchor: We develop three agents that autonomously perform alignment auditing
  tasks.
validation: schema, Chinese text, exact source anchor, source version
---

# 构建与评估对齐审计智能体

研究构建了调查、行为评估和广度优先红队三类智能体，并用人为植入对齐问题的模型检验其发现问题的能力。在较现实的开放调查设置中，调查智能体成功率为 13%，汇总多次调查并继续验证后提升至 42%；评估智能体在 88% 的运行中正确区分带有指定行为的模型与基线，广度优先红队发现了十种植入行为中的七种。团队也将这些工具用于实际模型审计，但仍需人工复核与指导。

**阅读价值：**为自动化安全审计提供可复用的任务划分、已知缺陷测试环境和工具消融思路，并揭示语义搜索、可解释性工具与多次调查汇总的作用。

**证据与限制：**主要量化结果来自人工植入问题，部分环境同时用于开发与测试；智能体容易固守早期假设、遗漏细微行为并丢失调查状态，成功率不能解释为真实风险覆盖率。

[原文](https://alignment.anthropic.com/2025/automated-auditing)
