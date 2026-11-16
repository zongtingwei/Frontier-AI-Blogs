# Calendar API 读写外出办公与专注时间事件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-11-17

Google Calendar API 扩展了对 Out of Office 和 Focus Time 事件的读写能力，开发者可将用户可用性与外部系统同步，例如根据休假申请自动创建外出事件，或为培训自动安排专注时间。API 还支持读取特定事件类型、设置自动拒绝会议和免打扰状态；更新后事件会返回完整属性及实际用户作为组织者。

### 用途

可将 HR、培训、工位等系统与日历状态联动，减少用户在多个系统中重复录入。

### 证据与限制

开发者需要使用 eventType 区分普通、外出、专注时间和工作地点事件，并检查对旧返回值的隐含假设。Out of Office 与 Focus Time 的可用 Workspace 版本不同，具体范围以博客列出的版本为准。

[原文](https://workspaceupdates.googleblog.com/2023/11/calendar-api-read-write-out-of-office-and-focus-time-events.html)
