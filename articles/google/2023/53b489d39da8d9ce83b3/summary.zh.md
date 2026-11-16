---
article_id: 53b489d39da8d9ce83b3
source_content_hash: 1a354063c7fe428c4918559325483ef221c8eef955d9faffbaa5b79c2fac32df
generated_at: '2026-11-16T11:44:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1a354063c7fe428c4918
source_anchor: With this feature, you can now quickly identify if other members of
  a group have read your latest message within a Chat stream
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:33+00:00'
  source_content_hash: 1a354063c7fe428c4918559325483ef221c8eef955d9faffbaa5b79c2fac32df
  reading_scope: full_text
---

# Google Chat 群组私信新增已读回执

Google Chat 群组直接消息新增已读回执，用户可以看到群组成员是否读过自己在 Chat 串流中的最新消息。该功能不提供管理员或用户开关，已读回执只显示在不超过 20 人的 Chat 中，不适用于 spaces。

**阅读价值：**团队成员可据此判断消息是否已被看到，调整等待回复的预期，或确认某个主题在群组私信中的可见性。功能面向所有 Google Workspace 客户和个人 Google 账号。

**证据与限制：**已读回执仅适用于 20 人以内的群组直接消息，不显示在 spaces 中；用户无法自行启用或关闭。博客描述的是逐步 rollout，Rapid 和 Scheduled Release 域从 2023 年 6 月 29 日起推出，未提供回复速度或沟通效率的实测结果。

[原文](https://workspaceupdates.googleblog.com/2023/06/see-read-receipts-for-messages-in-google-chat.html)
