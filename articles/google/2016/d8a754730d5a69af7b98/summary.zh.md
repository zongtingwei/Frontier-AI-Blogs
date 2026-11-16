---
article_id: d8a754730d5a69af7b98
source_content_hash: 2ca1539776cc3aec1b82b4950b0b24d07cb78db0c17c80d286ed0d153f4e7ff6
generated_at: '2026-11-16T12:54:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 2ca1539776cc3aec1b82
source_anchor: We’re introducing new Access Checker settings in the Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:38+00:00'
  source_content_hash: 2ca1539776cc3aec1b82b4950b0b24d07cb78db0c17c80d286ed0d153f4e7ff6
  reading_scope: full_text
---

# Google Drive 文件共享新增 Access Checker 管理控制

Google 在 Admin 控制台新增 Access Checker 设置，让管理员控制用户在通过 Gmail 链接、评论提及、Sheets 受保护区域或 Calendar 邀请共享文件时可见的共享选项。允许外部公开共享的域可在“仅收件人、域内或公开”“仅收件人或域内”“仅收件人”之间选择；禁止外部公开共享的域可在前两种受限选项之间选择。实际选项由文件所有者所在域的策略决定，多文件共享时采用最不宽松的策略。

**阅读价值：**管理员可把自动共享提示限制在组织允许的范围内，降低员工意外公开文件的风险，并在跨域、多文件场景下保持统一的最严格政策。

**证据与限制：**该功能要求管理员配置域级共享策略；发布时允许外部公开共享的域默认选择最宽松选项，禁止外部公开共享的域默认选择“仅收件人或域内”。公告没有提供安全事件减少或用户行为变化数据。

[原文](https://workspaceupdates.googleblog.com/2016/01/increased-control-over-google-drive.html)
