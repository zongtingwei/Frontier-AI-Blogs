---
article_id: f693bc778d3046a304c2
source_content_hash: 6d598e1a35680d9aaabc2453c576928a0b68c1c5cae0e50b20c7c42d17d44907
generated_at: '2026-11-16T12:47:06+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 6d598e1a35680d9aaabc
source_anchor: Now, we’re enhancing session length controls by allowing you to exempt
  specific applications from the reauth policy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:47:06+00:00'
  source_content_hash: 6d598e1a35680d9aaabc2453c576928a0b68c1c5cae0e50b20c7c42d17d44907
  reading_scope: full_text
---

# 允许特定应用豁免会话时长策略

Google Cloud 会话控制新增可信应用豁免机制。Cloud Identity 管理员可将无法妥善处理重新认证、或使用用户凭据执行服务器到服务器任务的特定应用加入可信列表，使其他 GCP 管理界面继续执行会话时长限制。该功能默认关闭，需要管理员手动启用。

**阅读价值：**适合逐步部署重新认证策略，在降低敏感数据未授权访问风险的同时，避免少数不兼容应用因会话到期而崩溃或无法运行。

**证据与限制：**豁免应用不会受到会话时长约束，可能降低统一重新认证策略的覆盖范围；功能仅面向管理员，原文未说明具体会话时长或应用兼容性测试结果。

[原文](https://workspaceupdates.googleblog.com/2020/11/session-length-cloud-console-update-exempt-apps.html)
