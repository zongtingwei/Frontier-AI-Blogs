# Google Docs迁移到画布渲染或影响 Chrome 扩展

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-05-11

博客介绍 Google Docs 将在数月内从 HTML 渲染迁移到基于 canvas 的渲染，以改善性能和跨平台显示一致性，预计不会改变 Docs 功能。依赖文档 HTML 结构的部分 Chrome 扩展可能失效；官方建议使用 Workspace Add-ons 框架，并说明屏幕阅读器、盲文设备和放大功能等受支持辅助技术不受影响。

### 用途

适合管理员盘点现有扩展，开发者迁移到受支持的 Workspace API 和集成点。

### 证据与限制

博客只说明可能影响部分扩展，未列出具体受影响扩展或性能数据；迁移按数月逐步进行，结论属于当时计划。

[原文](https://workspaceupdates.googleblog.com/2021/05/Google-Docs-Canvas-Based-Rendering-Update.html)
