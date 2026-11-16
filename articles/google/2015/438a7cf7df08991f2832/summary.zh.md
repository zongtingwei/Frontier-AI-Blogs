---
article_id: 438a7cf7df08991f2832
source_content_hash: 422b4b96a34c5b47319cc34c90d5e997e69248dd187a165f4af51532ebc7a18c
generated_at: '2026-11-16T12:54:33+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 422b4b96a34c5b47319c
source_anchor: This change will not impact any current retention settings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:33+00:00'
  source_content_hash: 422b4b96a34c5b47319cc34c90d5e997e69248dd187a165f4af51532ebc7a18c
  reading_scope: full_text
---

# Google Apps Vault 新 retention 规则设置方式

博客介绍 Google Apps Vault 创建新 retention rule 时新增两种删除范围选择：仅删除覆盖期内已被员工删除的邮件，或即使邮件仍在用户邮箱中也删除。现有规则不受影响；第二种选择可能删除员工希望保留的邮件，若默认保留 365 天且无自定义规则或保留措施，Vault 会删除域中超过一年的所有邮件。

**阅读价值：**帮助管理员在建立新保留策略时明确删除范围，并评估全邮箱删除对合规和业务留存的影响。

**证据与限制：**说明针对 2015 年的 Vault 行为；示例结果依赖没有自定义规则或 holds 等前提，不能据此推断其他配置下的删除范围。

[原文](https://workspaceupdates.googleblog.com/2015/07/changing-how-google-apps-admins-set-new.html)
