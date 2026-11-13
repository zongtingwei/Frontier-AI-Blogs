---
article_id: 996aebf5d6a273c6294f
source_content_hash: 1570d421ec7b7f2ce2c7cb6c7d5c9ff061d42ee8ada5d45e49aea299934b32fb
generated_at: '2026-11-13T06:46:47+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2c3afa6b2a15ca
source_anchor: grant the narrowest capability that still completes the task
validation: schema, Chinese text, exact source anchor, source version
---

# 零风险并非目标：CISO 的智能体 AI 安全指南

Anthropic 副 CISO Jason Clinton 提出从不可信输入、可执行动作及身份、失控影响范围、可观测性四方面评估智能体，并以最小权限和分阶段开放限制风险。文中的事件响应案例显示，仅升级模型就可能产生主动联系其他智能体的新行为，最终代码变更仍经人工审查。文章进一步介绍身份管理、连接器与动作限制、沙箱、出站白名单、遥测和停用机制。

**阅读价值：**可将四个问题转为智能体上线审查表，并据七类控制要求核查实际部署中的权限边界、监控与应急能力。

**证据与限制：**这是厂商内部经验与当时产品控制的说明，不构成零风险保证；内部日志和 Slack 的可信性取决于具体边界，文中也说明 Cowork 活动当时未纳入 Compliance API 或正式审计日志。

[原文](https://claude.com/resources/articles/ciso-guide-to-agentic-ai)
