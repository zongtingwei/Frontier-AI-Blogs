---
article_id: 023195cc8894be1b682a
source_content_hash: da4640633961d21e2673f8b7d58a6d5442b5d93ce24b4e3fab3063c16cec26f9
generated_at: '2026-11-16T11:47:00+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: da4640633961d21e2673
source_anchor: When using Client-side encryption for Calendar events, your event description,
  attachments, and Meet data is indecipherable to Google servers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:00+00:00'
  source_content_hash: da4640633961d21e2673f8b7d58a6d5442b5d93ce24b4e3fab3063c16cec26f9
  reading_scope: full_text
---

# Google Calendar 客户端加密进入测试版

博客介绍，Google Workspace Client-side encryption beta 扩展到 Google Calendar。启用后，事件描述、附件和 Meet 数据对 Google 服务器不可解读，客户自行控制加密密钥及访问密钥的身份服务；事件标题、时间和参会者等其他项目仍使用标准加密。

**阅读价值：**适合对日历内容、附件和会议数据有更严格保密、数据主权或合规要求的组织进行试点评估。

**证据与限制：**当时仅 Enterprise Plus、Education Plus 和 Education Standard 客户可申请 beta，且管理员默认关闭并需配置身份提供商。加密不会覆盖事件所有字段；博客描述的是 beta 资格和能力，不是普遍可用或合规结果保证。

[原文](https://workspaceupdates.googleblog.com/2022/10/client-side-encryption-beta-google-calendar.html)
