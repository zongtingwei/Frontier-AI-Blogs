---
article_id: 58afdbee218e6f0069be
source_content_hash: 9c065eebc4902546d0f02ccbb53a83c0961a3f9923554958d17ae86af619ca32
generated_at: '2026-11-16T12:45:44+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9c065eebc4902546d0f0
source_anchor: Monitor Mode will not block end users. Instead, it will show how the
  policy will block
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:43+00:00'
  source_content_hash: 9c065eebc4902546d0f02ccbb53a83c0961a3f9923554958d17ae86af619ca32
  reading_scope: full_text
---

# 用 Monitor Mode 评估 Context-Aware Access 政策影响

博客介绍管理员可在部署 Context-Aware Access（CAA）政策前启用 Monitor Mode，观察政策随时间可能阻止哪些用户访问。该模式不会阻断终端用户，而是通过 CAA 审计日志展示潜在影响，并支持 Google Workspace、其他 Google 应用和第三方 SAML 应用。

**阅读价值：**适合管理员在正式启用访问限制前识别受影响用户和应用，降低安全策略上线造成业务中断的风险。

**证据与限制：**Monitor Mode 只展示可能的阻断影响，不会实际执行阻断；博客未说明预测与实际策略结果之间的准确率或覆盖差异。功能仅面向列出的 Enterprise、Education 和 Cloud Identity Premium 版本。

[原文](https://workspaceupdates.googleblog.com/2023/10/context-aware-access-monitor-mode.html)
