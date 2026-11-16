# Google Chat 改进空间创建：名称去重与类型配置

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-01-25

博客介绍，Google Chat 将阻止在同一公司域内创建或重命名为已存在的空间名称；通过 Chat API 创建的空间从2024年6月3日起也会受到该限制。新的创建流程允许选择 Collaboration 或 Announcements 类型，并在创建后按类型提供添加成员、共享文件、分配任务、管理权限、添加指南等选项。

### 用途

团队可用唯一名称减少误入空间的风险，并在创建时区分协作讨论和单向公告；开发者应在截止日期前处理 Chat API 新增的重复名称错误。

### 证据与限制

已有同名空间不会受到影响；博客未提供管理员开关。网页端按 Rapid/Scheduled Release 分批推出，移动端计划于2024年第一季度末提供，实际可见时间可能不同。

[原文](https://workspaceupdates.googleblog.com/2024/01/improving-space-creation-in-google-chat.html)
