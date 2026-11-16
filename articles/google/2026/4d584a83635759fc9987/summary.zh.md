---
article_id: 4d584a83635759fc9987
source_content_hash: 33cf8c0842e62c8ecfc3c65a42a9081a120abe54a9ce20420e0e98757bac03dc
generated_at: '2026-11-16T11:31:33+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 33cf8c0842e62c8ecfc3
source_anchor: by permitting transfers between users in the same organization without
  sending emails or requiring confirmation from the recipient.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:32+00:00'
  source_content_hash: 33cf8c0842e62c8ecfc3c65a42a9081a120abe54a9ce20420e0e98757bac03dc
  reading_scope: full_text
---

# Calendar API 新增次级日历所有权转移与组织筛选能力

博客介绍 Calendar API 两项增强：管理员可在同一组织用户间转移指定次级日历，无需发送邮件或接收者确认；组织筛选器则可结合用户列表与 dataOwner 字段盘点归属，为次级日历随所有者生命周期变化做准备。两项功能当时面向所有 Workspace 客户，转移 API 与组织筛选器分别计划自2026年6月18日和7月6日起逐步推出，各最多15天可见。

**阅读价值：**可用于编写组织次级日历盘点和定向转移脚本，在删除用户前检查日历归属并安排接管。

**证据与限制：**转移范围限同一组织内的次级日历；原文未说明跨组织转移或主日历支持，组织筛选器与转移 API 的推出时间也不同。

[原文](https://workspaceupdates.googleblog.com/2026/06/secondary-calendar-management-API.html)
