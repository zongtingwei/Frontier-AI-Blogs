# Google Drive 将调整第三方 Cookie 下载要求

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-10-16

博客说明，受浏览器逐步淘汰第三方 Cookie 影响，Drive 自 2024 年 1 月 2 日起将为第三方网站提供下载时不再要求嵌入的第三方 Cookie；这不同于从 Drive 下载文件。依赖 Drive 下载 URL 的工作流或应用需要改用 Drive and Docs 发布流程，并可通过 iframe 嵌入内容。

### 用途

管理员、开发者和网站维护者可据此审计依赖下载 URL 的代码，改用发布 URL 或 Drive 提供的嵌入 iframe，降低流程中断风险。

### 证据与限制

公告针对当时计划的切换日期和所有 Workspace 及个人 Google Account 用户；它没有说明每种应用迁移后的兼容性，也不等同于普通 Drive 文件下载流程的变化。

[原文](https://workspaceupdates.googleblog.com/2023/10/upcoming-changes-to-third-party-cookies-in-google-drive.html)
