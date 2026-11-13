---
article_id: d3d38ded1c6032b4580b
source_content_hash: 355676d777593f7cb65ec373c70f610f88a4b210c873b5df9b9aa4e33cb5a485
generated_at: '2026-11-13T07:19:37+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b0e7e9b29aff48
source_anchor: These labs generated over 16 million exchanges with Claude through
  approximately 24,000 fraudulent accounts
validation: schema, Chinese text, exact source anchor, source version
---

# Anthropic 报告对模型蒸馏攻击的检测与防范

Anthropic 在文中指称 DeepSeek、Moonshot 和 MiniMax 通过约2.4万个欺诈账户与 Claude 进行逾1600万次交互，以提取推理、工具使用和编程等能力，并说明其依据请求元数据、网络基础设施和流量模式进行归因。文章区分正常蒸馏与违反访问规则的能力提取，介绍行为检测、情报共享、访问控制和输出防护措施，并提出有关安全风险与出口管制的政策判断。

**阅读价值：**可供模型服务运营者参考跨账户协同行为、重复任务结构和能力集中型流量等检测线索，并了解平台方的防护思路。

**证据与限制：**归因、规模和违规判断来自 Anthropic 单方报告，文中未提供可独立复核的完整日志；下游安全风险与出口管制论点不等于已验证的具体危害结果。

[原文](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)
