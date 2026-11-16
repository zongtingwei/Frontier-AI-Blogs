# Workspace Intelligence 引入跨应用上下文与管理员数据源控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-22

博客介绍 Workspace Intelligence，利用 Gmail、Chat、Calendar 和 Drive（含 Docs、Sheets、Slides）的数据为 Gemini 提供工作上下文，减少每次查询手动补充资料的需要。该系统当时默认开启，管理员可按域、组织部门或群组禁用指定数据源，终端用户没有单独设置；禁用会停止主动搜索该来源，但用户在提示中明确指定的文件或来源仍可用于回答。

### 用途

可帮助管理员区分自动检索范围与用户主动指定材料的使用范围，在规划跨应用 AI 功能时设置数据源策略。

### 证据与限制

禁用数据源不等于全面阻止 Gemini 使用该来源内容。官方声明系统遵循用户既有访问权限，数据不用于训练生成式 AI 模型或广告；这些属于产品隐私承诺，原文未附独立审计。公告面向列出的 Workspace 版本和附加许可，计划从2026年4月22日起在1至3天内推出。

[原文](https://workspaceupdates.googleblog.com/2026/04/introducing-workspace-intelligence-with-admin-controls.html)
