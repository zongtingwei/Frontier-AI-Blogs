---
article_id: ba54f2bdef2b1f801c08
source_content_hash: 3ba890aedf089b26c9673f4f08eb768678201f858a63b6e5a4ef3ac623e3d595
generated_at: '2026-11-16T11:42:53+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3ba890aedf089b26c967
source_anchor: We are making two improvements to the space creation flow in Google
  Chat
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:52+00:00'
  source_content_hash: 3ba890aedf089b26c9673f4f08eb768678201f858a63b6e5a4ef3ac623e3d595
  reading_scope: full_text
---

# Google Chat 改进空间创建：名称去重与类型配置

博客介绍，Google Chat 将阻止在同一公司域内创建或重命名为已存在的空间名称；通过 Chat API 创建的空间从2024年6月3日起也会受到该限制。新的创建流程允许选择 Collaboration 或 Announcements 类型，并在创建后按类型提供添加成员、共享文件、分配任务、管理权限、添加指南等选项。

**阅读价值：**团队可用唯一名称减少误入空间的风险，并在创建时区分协作讨论和单向公告；开发者应在截止日期前处理 Chat API 新增的重复名称错误。

**证据与限制：**已有同名空间不会受到影响；博客未提供管理员开关。网页端按 Rapid/Scheduled Release 分批推出，移动端计划于2024年第一季度末提供，实际可见时间可能不同。

[原文](https://workspaceupdates.googleblog.com/2024/01/improving-space-creation-in-google-chat.html)
