# Admin console 中部分 Google Meet 硬件信息将不再可访问

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-12-19

博客介绍 Google Meet 硬件信息访问方式调整：Meet 设备列表页的导出将不再包含 assignedCalendarGeneratedResourceName、assignedRoomResourceName、assignedRoomBuilding、assignedRoomFloor 四个字段，硬件问题告警邮件也不再包含“Asset location”值。这些信息仍可在设备详情页的 Calendar 卡片中查看，或使用资源日历邮箱通过 Admin SDK API 的 resources.calendars.list 方法查询。该变更于 2024 年 1 月 2 日开始逐步推出，影响所有使用 Meet 硬件设备的 Workspace 客户，端用户无需操作。

### 用途

管理员可提前了解导出字段和告警邮件内容的变化，改用设备详情页或 Admin SDK API 获取会议室位置信息，避免工作流程中断。

### 证据与限制

查询 API 需具备资源日历邮箱；详情以官方帮助中心文档为准。

[原文](https://workspaceupdates.googleblog.com/2023/12/certain-google-meet-hardware-information-no-longer-accessible-on-admin-console.html)
