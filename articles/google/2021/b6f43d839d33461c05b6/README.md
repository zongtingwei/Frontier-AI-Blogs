# 共享链接直接打开 Office 文件编辑

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-08-02

博客介绍一项 Google Drive 更新：通过共享链接打开存储在 Drive 中的兼容 Microsoft Office 文件时，将直接进入 Google Docs、Sheets 或 Slides 编辑，而不再先显示预览模式，以便更快开始编辑和协作。该变化同时更新 Google Drive API 中共享链接的 alternateLink 和 webViewLink 字段，默认向用户启用，管理员没有单独控制项。

### 用途

适合需要通过共享链接协作编辑 Office 文件的团队，可减少从预览页进入编辑器的步骤；使用 Google Drive API 的集成也应检查并适配更新后的链接字段。

### 证据与限制

这是 2021 年官方博客对功能上线方式的说明，未提供编辑性能、协作效果或兼容文件类型的额外测试结果。功能按域逐步发布，具体可见时间取决于发布节奏；博客称其面向 Google Workspace 及 G Suite Basic、Business 客户。

[原文](https://workspaceupdates.googleblog.com/2021/08/directly-open-office-editing-from.html)
