---
article_id: ceee0da278a4d968792b
source_content_hash: 28d0c1f033baf54128fb30bd894736bce35ba9131a6a7fba06444a11bf158bb3
generated_at: '2026-11-16T06:32:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 28d0c1f033baf54128fb
source_anchor: they can write and execute code, manage files, and complete tasks that
  span multiple applications
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:32:03+00:00'
  source_content_hash: 28d0c1f033baf54128fb30bd894736bce35ba9131a6a7fba06444a11bf158bb3
  reading_scope: full_text
---

# Anthropic 介绍可信 AI Agent 的实践原则与安全设计

博客介绍 Anthropic 构建 AI agent 的五项原则：人类可控、对齐用户意图、安全交互、透明与隐私。文章解释 agent 由模型、harness、工具和环境四层组成，并以 Claude Cowork 报销示例、Claude Code 的 Plan Mode、多 subagent 协调说明权限配置与计划审批如何落实人类控制。安全方面讨论 prompt injection 攻击的多层防御（模型训练识别、生产流量监控、外部红队测试），并建议 NIST 等标准化机构建立抗注入与不确定性呈现的共享基准。

**阅读价值：**帮助产品与安全团队理解 agent 系统各层的监督点设计，如权限分级、计划审批模式、何时让 agent 暂停询问用户，以及生态层面（基准、证据共享、MCP 开放标准）的治理思路。

**证据与限制：**内容为 Anthropic 基于自家产品的设计经验与官方报告，训练效果（如复杂任务中 Claude 主动确认频率约翻倍）来自其自报研究；公司承认现有防御不能完全抵御 prompt injection，生态建议属参考性主张而非已验证标准。

[原文](https://www.anthropic.com/research/trustworthy-agents)
