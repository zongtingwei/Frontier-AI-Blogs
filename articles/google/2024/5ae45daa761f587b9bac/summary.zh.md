---
article_id: 5ae45daa761f587b9bac
source_content_hash: 1361b3b62eaa4c3c00e3ebf5a0c049f2ee687b49da138fc8e818e04adb5223c6
generated_at: '2026-11-16T11:42:42+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1361b3b62eaa4c3c00e3
source_anchor: This functionality is now generally available to all Workspace developers
  and admins
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:42+00:00'
  source_content_hash: 1361b3b62eaa4c3c00e3ebf5a0c049f2ee687b49da138fc8e818e04adb5223c6
  reading_scope: full_text
---

# Google Chat API 消息平台数据导入正式开放

Google Workspace开发者和管理员现在可使用Google Chat API，将其他消息平台的数据导入Google Chat。导入模式空间支持消息、附件、回应、成员和空间等REST资源，并可保留空间与消息的历史创建时间；导入期间空间对终端用户隐藏且关闭通知。历史成员必须在导入模式期间导入，其他成员需在导入完成后创建。

**阅读价值：**迁移团队聊天系统时，可用导入模式集中导入历史消息及其附件、回应和成员信息，并保留时间背景、减少迁移期间用户干扰。开发者可据此构建迁移应用，管理员可规划从其他平台过渡。

**证据与限制：**成员必须属于同一域，空间仅支持SpaceType.SPACE；历史成员不能在导入模式结束后补导入，其他源平台成员则须之后创建。博客说明的是API工作流与可用性，不代表迁移结果或数据完整性已被独立评测。

[原文](https://workspaceupdates.googleblog.com/2024/03/import-data-from-other-messaging-platforms-with-google-chat-api.html)
