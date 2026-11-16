# Google Endpoint Management 调整 Windows 本地管理员权限控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-17

博客介绍，Google Endpoint Management 更新了受管 Windows 10 和 Windows 11 设备的管理员权限设置，简化配置，并提高保留本地管理员访问权限时管理特定 Workspace 用户的灵活性。原有“Replace”行为会先移除本地管理员组的所有现有成员，再加入指定的新成员；文章称更新当时已可用，但未说明新增选项的具体操作语义。

### 用途

可用于检查设备权限策略是否需要保留现有本地管理员，并据此查阅管理文档调整配置。

### 证据与限制

正文未详述替代“Replace”的具体模式或迁移行为。适用版本列为 Business Plus、Enterprise Standard/Plus、Enterprise Essentials/Essentials Plus、Frontline Starter/Standard/Plus、Cloud Identity Premium、Education Standard/Plus 及 Endpoint Education 附加组件；无终端用户设置。

[原文](https://workspaceupdates.googleblog.com/2026/02/improvements-to-local-controls-Windows-devices.html)
