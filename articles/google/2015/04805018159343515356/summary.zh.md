---
article_id: 04805018159343515356
source_content_hash: 63ae9a4a3df7ddb688d92bb8959030c05d54c5bb62217ffe11e79211babeeb88
generated_at: '2026-11-16T13:13:22+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 63ae9a4a3df7ddb688d9
source_anchor: Drive will also start checking if all event invitees have access to
  attached files
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:21+00:00'
  source_content_hash: 63ae9a4a3df7ddb688d92bb8959030c05d54c5bb62217ffe11e79211babeeb88
  reading_scope: full_text
---

# Google Calendar 网页端和 API 改进活动附件

博客介绍 Google Calendar 活动附件功能从 Labs 转为网页端默认发布。用户可以把 Google Drive 中的会议记录、演示文稿或其他文件附加到日历活动，并向所有受邀者提供；除非管理员禁用了 Google Drive，否则活动中会显示“Add attachment”链接。Drive 还会检查所有受邀者是否有附件访问权限，并在需要时询问是否授予权限；开发者也可以通过 Calendar API 为活动添加 Drive 文件。

**阅读价值：**适合会议协作和日程自动化：组织者可在活动中集中提供材料，系统可辅助处理受邀者的文件访问权限，开发者也能通过 API 创建带附件的活动。

**证据与限制：**原文未说明更广泛的平台支持、权限授予后的具体规则或其他访问控制细节；功能对禁用 Google Drive 的域名不提供。

[原文](https://workspaceupdates.googleblog.com/2015/06/event-attachment-improvements-for.html)
