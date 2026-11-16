---
article_id: f2d40a2c25610c121fd1
source_content_hash: 489f45f6814956b58103f397316417ff9d417721bf33248cc08e064b6bad0a08
generated_at: '2026-11-16T11:38:48+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 489f45f6814956b58103
source_anchor: direct messages with external participants will respect the retention
  policy of the user who created the conversation.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:48+00:00'
  source_content_hash: 489f45f6814956b58103f397316417ff9d417721bf33248cc08e064b6bad0a08
  reading_scope: full_text
---

# Google Chat 调整一对一私信的保留与自动删除规则

博客宣布外部一对一私信的 Chat 界面将遵循会话创建者的保留策略，已应用 Vault 策略的用户，其 Vault 与数据导出访问不受此变更影响。同组织用户策略冲突时采用较长保留期，自定义规则优先于默认规则；自动删除则对双方界面生效，双方均有设置时采用较短期限，Vault 仍按保留策略保存。新会话计划自2025年5月1日起适用，旧会话6月2日起迁移，预计8月1日完成。

**阅读价值：**可用于核查外部聊天设置、Vault 策略及导出安排：公告计划将受影响私信额外保留至2026年2月1日，供组织下载，并建议2025年8月1日后使用 is:externalmanaged 搜索外部管理会话以缩小导出范围。

**证据与限制：**未使用 Vault 或未应用 Vault 策略的用户，Chat 界面及数据导出的会话访问可能减少。迁移完成时间属于当时预期，额外保留属于限时安排，不能据此判断今天的数据可用性。

[原文](https://workspaceupdates.googleblog.com/2025/03/changes-to-retention-policy-for-direct-messages-with-external-participants.html)
