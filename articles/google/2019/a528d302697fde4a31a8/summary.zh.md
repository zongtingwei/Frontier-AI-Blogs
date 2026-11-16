---
article_id: a528d302697fde4a31a8
source_content_hash: c42925bdb37b6020de0b985a2cf6e092edd933b4cd3592c07f0f203622974862
generated_at: '2026-11-16T12:50:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c42925bdb37b6020de0b
source_anchor: Security sandbox for Gmail (beta) detects the presence of previously
  unknown malware
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:34+00:00'
  source_content_hash: c42925bdb37b6020de0b985a2cf6e092edd933b4cd3592c07f0f203622974862
  reading_scope: full_text
---

# Gmail 安全沙箱 beta：邮件附件深度恶意软件扫描

博客介绍 Gmail Security Sandbox beta，会在邮件投递前把附件放入隔离环境中虚拟执行，并分析其对操作系统的副作用，以识别未知恶意软件、嵌入式脚本和零日威胁。管理员可按组织单位配置触发深度扫描和隔离规则；检测到的恶意软件默认进入垃圾邮件，也可改为隔离，并在 G Suite Security Center 中查看报告。受影响邮件的投递可能因扫描延迟数分钟。

**阅读价值：**适合需要在传统检测之外，对附件宏、JavaScript 或其他可能携带复杂恶意行为的邮件增加投递前检查的管理员。

**证据与限制：**这是当时的 beta 功能，默认关闭，仅适用于 G Suite Enterprise 和 G Suite Enterprise for Education。文章没有给出检测率、误报率、扫描耗时分布或对邮件投递影响的量化结果。

[原文](https://workspaceupdates.googleblog.com/2019/04/gmail-security-sandbox-advanced-malware-protection.html)
