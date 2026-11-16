---
article_id: 7eb2de9dccf55d085d9a
source_content_hash: 25593e5907a3f59f5e7b196bcc010c643db9ba38257556f8ec71c843d6dc1fb8
generated_at: '2026-11-16T13:04:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 25593e5907a3f59f5e7b
source_anchor: the first time we’ve identified an attacker, or threat actor, using
  a zero-day exploit
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:04:27+00:00'
  source_content_hash: 25593e5907a3f59f5e7b196bcc010c643db9ba38257556f8ec71c843d6dc1fb8
  reading_scope: full_text
---

# AI 驱动威胁与 Google 的防御措施

博客介绍 Google Threat Intelligence Group 报告的一项发现：Google 首次识别到攻击者使用了其认为由 AI 开发的零日漏洞利用程序，该攻击原计划进行大规模攻击，但主动反向发现可能阻止了行动。Google 同时说明通过分类器、模型内防护、停用恶意账户，以及 Big Sleep 和 CodeMender 等系统来发现和修复漏洞。

**阅读价值：**可用于了解官方披露的 AI 辅助攻击观察，以及模型滥用防护、漏洞发现和自动修复的防御思路。

**证据与限制：**“由 AI 开发”和“可能阻止攻击”是 Google 的判断与表述；摘要未提供漏洞细节、攻击样本、独立取证或防御效果评估。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-threat-intelligence-group-report)
