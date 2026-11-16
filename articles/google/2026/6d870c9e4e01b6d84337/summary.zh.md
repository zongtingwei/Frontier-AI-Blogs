---
article_id: 6d870c9e4e01b6d84337
source_content_hash: 35b2f66c4836b18fdf3352d13c75d4510809240163eb9d7ccf3763582ec09d9c
generated_at: '2026-11-16T11:33:45+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 35b2f66c4836b18fdf33
source_anchor: DLP rules scan free-text fields in the event, including the event’s
  title, description, and location fields.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:45+00:00'
  source_content_hash: 35b2f66c4836b18fdf3352d13c75d4510809240163eb9d7ccf3763582ec09d9c
  reading_scope: full_text
---

# Google Calendar 测试版 DLP 扩展至日程标题、地点与描述

博客介绍 Google Calendar 的 DLP 测试版，将敏感数据保护从会议邀请附件扩展至日程标题、描述和地点等自由文本字段，管理员可选择审计、警告或阻止违规创建与更新。规则按所有者所属组织部门应用，主日历取日程组织者，次级日历取日历所有者；网页端弹窗提示，Android、iOS 或 API 更新被阻止时则通过自动邮件说明原因。

**阅读价值：**可用于把日历文本纳入组织的数据防泄漏策略，并让用户获知被拦截的具体原因。

**证据与限制：**当时需在2026年2月27日前申请测试，等待邮件通知后使用；默认关闭，可按组织部门或群组启用。公告仅列指定 Enterprise、Frontline、Education 和 Cloud Identity Premium 版本，且版本列表存在文本粘连；未提供检测准确率或泄漏减少数据。

[原文](https://workspaceupdates.googleblog.com/2026/02/data-loss-prevention-policies-for.html)
