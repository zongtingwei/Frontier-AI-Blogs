# Google Picker 将支持预选 Drive 文件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-11-21

博客介绍 Google Picker API 的 Class DocsView 新方法 setFileIds(fileIds)。开发者可把用户已经提供的 FileId 传入选择器，使界面预先定位到指定文件，并直接请求用户授予这些文件的 OAuth 访问权限，从而缩短授权路径并保持应用流程连贯。

### 用途

适合聊天界面或其他已获得文件 ID 的应用，减少用户重复浏览 Drive 和选择文件的步骤。

### 证据与限制

这是开发者接口更新，没有管理员控制或终端用户设置；博客说明的全面 rollout 从 2025 年 1 月 20 日开始，适用于 Workspace 客户和 Workspace Individual 订阅者。

[原文](https://workspaceupdates.googleblog.com/2024/11/new-file-picker-method-for-pre-selecting-google-drive-files.html)
