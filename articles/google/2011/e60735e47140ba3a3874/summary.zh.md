---
article_id: e60735e47140ba3a3874
source_content_hash: 3894d4a81395eca9f656474e2a266c6da7ff6c7452000f5a01c2a7b99b659079
generated_at: '2026-11-16T13:00:14+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3894d4a81395eca9f656
source_anchor: Please note that this change only affects new passwords and password
  resets, not any existing passwords.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:00:14+00:00'
  source_content_hash: 3894d4a81395eca9f656474e2a266c6da7ff6c7452000f5a01c2a7b99b659079
  reading_scope: full_text
---

# Google Apps 新增八字符最低密码长度

博客介绍 Google Apps 域名的新密码要求：管理员在控制面板管理用户密码时，最低长度由 6 个字符提高到 8 个字符。该变化只影响新建密码和密码重置，不影响现有密码；使用 Single Sign-On 的域名不受影响。密码同步系统若发送哈希密码，用户不受影响；发送明文密码的系统会受到影响，且原文不推荐这种做法。

**阅读价值：**可用于检查管理员密码策略、密码重置流程及密码同步系统是否符合当时的最低长度和传输要求。

**证据与限制：**原文没有说明更复杂的密码策略或具体哈希方案；影响范围取决于域名使用的认证和密码同步方式。

[原文](https://workspaceupdates.googleblog.com/2011/03/new-minimum-password-length-requirement.html)
