---
article_id: ce6beefdaae8b53abfd3
source_content_hash: 1ade2eaceb9a654bca3a9f734d8ffc69f5d32b1fc860c2838c089fabf062d279
generated_at: '2026-11-16T12:53:38+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1ade2eaceb9a654bca3a
source_anchor: This information can still be found by going to the device detail page
  under the Calendar card
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:36+00:00'
  source_content_hash: 1ade2eaceb9a654bca3a9f734d8ffc69f5d32b1fc860c2838c089fabf062d279
  reading_scope: full_text
---

# Admin console 中部分 Google Meet 硬件信息将不再可访问

博客介绍 Google Meet 硬件信息访问方式调整：Meet 设备列表页的导出将不再包含 assignedCalendarGeneratedResourceName、assignedRoomResourceName、assignedRoomBuilding、assignedRoomFloor 四个字段，硬件问题告警邮件也不再包含“Asset location”值。这些信息仍可在设备详情页的 Calendar 卡片中查看，或使用资源日历邮箱通过 Admin SDK API 的 resources.calendars.list 方法查询。该变更于 2024 年 1 月 2 日开始逐步推出，影响所有使用 Meet 硬件设备的 Workspace 客户，端用户无需操作。

**阅读价值：**管理员可提前了解导出字段和告警邮件内容的变化，改用设备详情页或 Admin SDK API 获取会议室位置信息，避免工作流程中断。

**证据与限制：**查询 API 需具备资源日历邮箱；详情以官方帮助中心文档为准。

[原文](https://workspaceupdates.googleblog.com/2023/12/certain-google-meet-hardware-information-no-longer-accessible-on-admin-console.html)
