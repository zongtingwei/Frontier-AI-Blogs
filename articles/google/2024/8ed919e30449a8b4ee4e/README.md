# 用于 Google Meet 文件的 Drive API 新 OAuth 权限范围

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-07-11

Google Drive API 新增 drive.meet.readonly OAuth scope，允许应用读取和下载用户 Drive 中由 Google Meet 创建或编辑的文件，包括会议文字记录、笔记和录制内容等。该细粒度权限旨在避免授予过宽的 Drive 访问范围，使应用只获得所需文件的访问权。

### 用途

开发者可用它为会议归档、文字记录或录制文件处理应用配置更具体的授权；管理员和开发者可据此调整 OAuth 同意屏幕及 API scope。

### 证据与限制

权限范围覆盖的是由 Google Meet 创建或编辑的文件，原文没有说它只覆盖 Meet 新建文件，也没有说明应用可访问其他 Drive 文件。功能可见性采用扩展 rollout，可能超过 15 天。

[原文](https://workspaceupdates.googleblog.com/2024/07/access-google-meet-artificats-with-new-drive-api-oauth-scope.html)
