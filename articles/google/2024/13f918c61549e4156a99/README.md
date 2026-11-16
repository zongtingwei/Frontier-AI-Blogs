# Calendar API 区分来自 Gmail 的日历事件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-05-30

自2024年5月30日起，未来日期的 Gmail 创建事件在 Calendar API 中使用 eventType“fromGmail”，组织者显示为邮件收件人，并支持 Events.list 和 Events.watch 按该类型筛选。客户端可能以不同样式显示并提供原始邮件链接。

### 用途

开发者可据此识别邮件导入事件、调整筛选逻辑，并避免对 fromGmail 事件执行受限更新。当前仅允许更新 reminders、colorId、visibility、status 和 extendedProperties。

### 证据与限制

原文称该变更按域逐步发布；过滤 eventType“default”将不再返回从邮件提取的事件。用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2024/05/google-calendar-api-event-type-fromgmail.html)
