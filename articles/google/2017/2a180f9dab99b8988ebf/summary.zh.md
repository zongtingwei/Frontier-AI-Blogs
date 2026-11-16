---
article_id: 2a180f9dab99b8988ebf
source_content_hash: 8b345f468cc40dd6c60d7800bee46c01b49e78c5a8cabd3588604af292b0d866
generated_at: '2026-11-16T11:27:48+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8b345f468cc40dd6c60d
source_anchor: We also look for subtler signals to confirm the sign-in doesn’t look
  funky
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:46+00:00'
  source_content_hash: 8b345f468cc40dd6c60d7800bee46c01b49e78c5a8cabd3588604af292b0d866
  reading_scope: full_text
---

# Google 如何通过邮件、登录与应用信号自动识别安全风险

博客介绍 Google 结合邮件来源、往来记录及登录设备和位置等信号识别垃圾邮件与可疑登录，并通过额外验证或通知应对风险；官方称 Gmail 收件箱平均垃圾邮件占比低于0.1%，2016年拦截相关账户入侵数亿次。网站与 Android 防护则结合 Safe Browsing、应用分析器及 Verify Apps；当时官方报告后者每天检查超过60亿个应用和4亿台设备。

**阅读价值：**可用于理解跨邮件、登录、网站和应用的多信号风险检测，以及自动拦截、追加验证、风险通知与应用移除之间的分工。

**证据与限制：**这些规模和效果数字均为当时官方报告；正文未提供独立验证、误报率或漏报率，也不能将检查次数或覆盖规模等同于全面防护效果。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/geeky-detective-work-protects-you-online-automatically)
