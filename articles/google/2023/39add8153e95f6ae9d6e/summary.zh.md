---
article_id: 39add8153e95f6ae9d6e
source_content_hash: 1b03d6d394da0d908ccf11373272b0a27a15a58d89370649081f101107189276
generated_at: '2026-11-16T11:43:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1b03d6d394da0d908ccf
source_anchor: When these actions are taken, Google will evaluate the session attempting
  the action
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:38+00:00'
  source_content_hash: 1b03d6d394da0d908ccf11373272b0a27a15a58d89370649081f101107189276
  reading_scope: full_text
---

# Gmail 敏感操作的强化身份验证

博客介绍了 Gmail 对创建、编辑或导入过滤器、添加转发地址以及启用 IMAP 的额外保护。系统会评估执行操作的会话，判定有风险时要求“Verify it’s you”，可通过第二可信因素确认；验证失败或未完成时，受信设备会收到“Critical security alert”。

**阅读价值：**可用于降低邮箱规则、转发和 IMAP 设置被未经授权修改的风险，并帮助管理员理解安全挑战的触发范围。

**证据与限制：**功能仅支持以 Google 作为身份提供方且在 Google 产品内执行的操作，SAML 用户暂不支持。博客记录了 2023 年 9 月 8 日暂停 rollout、9 月 28 日恢复；文中未给出风险判定规则。

[原文](https://workspaceupdates.googleblog.com/2023/08/stronger-protections-for-sensitive-gmail-actions.html)
