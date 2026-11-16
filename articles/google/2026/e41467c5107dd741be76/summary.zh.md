---
article_id: e41467c5107dd741be76
source_content_hash: f4e87d9e25e2fbd0df899cdd3d9e653568d5503e6a085eddda6524f6b441225f
generated_at: '2026-11-16T11:33:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f4e87d9e25e2fbd0df89
source_anchor: non-Google users can reserve a resource by simply adding its email
  address to the calendar event guest list.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:27+00:00'
  source_content_hash: f4e87d9e25e2fbd0df899cdd3d9e653568d5503e6a085eddda6524f6b441225f
  reading_scope: full_text
---

# Google Workspace 开放第三方日历预约共享资源的测试功能

博客介绍一项公开测试，允许非 Google 用户从第三方日历预约 Workspace 会议室、投影仪或公司车辆。管理员按资源授权指定用户或整个外部域后，用户把资源邮箱加入日程来宾列表即可预约；资源若配置自动回复，会按空闲情况接受或拒绝并邮件通知组织者。混用 Outlook 的组织还可配置 Calendar Interop，让用户按名称查找资源并在邀请前查看可用性。

**阅读价值：**为混用日历系统的组织提供共享资源预约流程，以及外部用户授权和 Outlook 可用性查询的配置思路。

**证据与限制：**当时为公开测试，默认关闭，须管理员按资源授权；覆盖公告列出的 Business、Enterprise、Education、Frontline 版本及 Nonprofits。2026年4月7日起扩展推出，可能超过15天；自动回复和 Outlook 查询分别依赖对应配置。

[原文](https://workspaceupdates.googleblog.com/2026/04/book-google-workspace-resources-from-third-party-calendars.html)
