# 共享云端硬盘内容管理者默认可共享文件夹

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-02-13

博客介绍一项共享云端硬盘设置：内容管理者现在默认可共享文件夹，同时保留编辑、整理和删除内容的权限。该默认设置只自动应用于新建共享云端硬盘，现有云端硬盘仍保持原行为；管理员可在控制台关闭，开发者也可通过 Drive API 批量更新。

### 用途

适合管理员调整共享云端硬盘的数据访问流程，也便于开发者用脚本或 GAM 批量迁移旧设置。

### 证据与限制

这是当时的 Google Workspace 功能公告；新设置只影响新建共享云端硬盘，旧云端硬盘需单独更新。功能不适用于 Business Starter、Frontline、旧版 G Suite Basic 和个人 Google 账户。

[原文](https://workspaceupdates.googleblog.com/2023/02/allow-disallow-content-managers-share-folders-default-setting.html)
