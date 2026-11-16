# Google Docs、Sheets、Slides API 新增程序化评论与建议支持

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-30

开发者现可通过 Docs、Sheets、Slides 各自的开发者 API 程序化创建、读取和管理评论；Docs API 还支持建议修订，可提交文本修改建议供用户审阅而非直接改动内容。Docs、Sheets、Slides 的 MCP 服务器中的程序化评论支持仍处于 developer preview。该功能自 2026 年 9 月 30 日起逐步推出，最长 15 天内可见。

### 用途

组织和开发者可将内部审阅工具、自动化内容流水线和项目跟踪系统直接接入 Workspace 编辑器：Docs API 可添加和回复评论并提交建议，Sheets API 支持单元格评论，Slides API 支持针对幻灯片及具体元素的评论。

### 证据与限制

评论与建议仅可经 API 操作，需遵守 API 能力范围；MCP 服务器相关支持仍为 developer preview；无管理员专属开关，但管理员可控制哪些应用访问 Workspace 数据。

[原文](https://workspaceupdates.googleblog.com/2026/09/programmatic-comment-and-suggestion.html)
