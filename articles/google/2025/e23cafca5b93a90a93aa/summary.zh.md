---
article_id: e23cafca5b93a90a93aa
source_content_hash: c098e49baaf215af1d2e7321a46bf8a89aa77a580fb9b2b90a7472b6852a951e
generated_at: '2026-11-16T11:28:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c098e49baaf215af1d2e
source_anchor: These patches are then routed to specialized "critique" agents, which
  act as automated peer reviewers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:28:33+00:00'
  source_content_hash: c098e49baaf215af1d2e7321a46bf8a89aa77a580fb9b2b90a7472b6852a951e
  reading_scope: full_text
---

# Google 推出 CodeMender、AI 漏洞奖励计划与 SAIF 2.0

博客介绍 CodeMender 利用 Gemini 推理能力，结合模糊测试和定理证明器分析漏洞根因，生成补丁后交由专门评审代理检查，再提交人工最终批准。Google 同时宣布独立的 AI 漏洞奖励计划，整合滥用与安全奖励规则，并说明内容安全问题应通过产品内反馈提交。SAIF 2.0 则补充代理风险图和控制指导，强调明确人类负责人、限制权限，以及行动和规划可观测。

**阅读价值：**可作为设计自动修补流程、区分漏洞报告与内容安全反馈渠道、建立代理权限和审计要求的参考。

**证据与限制：**文章未提供 CodeMender 修复成功率、回归缺陷率或修补提速的量化评测；补丁仍需人工最终批准，框架指导与奖励计划本身不能证明风险已消除。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools)
