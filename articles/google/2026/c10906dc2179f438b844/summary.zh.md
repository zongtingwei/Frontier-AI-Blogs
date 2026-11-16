---
article_id: c10906dc2179f438b844
source_content_hash: 6f679dc523aae0986e8ce2063d509ffd6a59b104822ea9101453e9ecf85c5464
generated_at: '2026-11-16T11:33:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 6f679dc523aae0986e8c
source_anchor: You can now assign or unassign Google Calendars to your Meet hardware
  devices in bulk
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:50+00:00'
  source_content_hash: 6f679dc523aae0986e8ce2063d509ffd6a59b104822ea9101453e9ecf85c5464
  reading_scope: full_text
---

# 通过 CSV 批量分配 Google Meet 硬件日历

博客介绍通过上传 CSV，为 Google Meet 硬件批量分配或取消分配日历，减少逐台操作；将 assignedCalendarResourceEmail 单元格留空即可解除绑定。个人日历可分配给多台设备，但会议室日历资源同一时间只能绑定一台，迁移需先上传解除绑定，再第二次上传分配；管理员必须拥有“Manage calendar assignment”权限。

**阅读价值：**为大量会议设备的日历配置和迁移提供操作依据，明确取消分配的方法及会议室资源迁移顺序。

**证据与限制：**缺少所需权限时，日历更新失败，但设置或组织部门等其他修改仍可能生效，不能将上传视为整体成功或失败。公告面向所有 Workspace 客户，计划于2026年3月9日起逐步推出，最长15天；节省时间的说法没有量化测量。

[原文](https://workspaceupdates.googleblog.com/2026/03/assign-google-calendars-to-google-meet.html)
