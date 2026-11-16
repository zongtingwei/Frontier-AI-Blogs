# 通过 Google Drive API 锁定文件内容

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-10-08

Google Drive API 新增 ContentRestriction 接口，可为任意文件类型添加或移除内容限制。文件锁定后，文件内容、标题和评论都不能修改；具有至少编辑权限的用户可通过 API 添加或移除限制，也可在网页版 Drive 中移除。

### 用途

可用于冻结权威版本、保护工作流或自动化流程中的文件，并在审查或审计期间暂停文档变更。

### 证据与限制

操作需要至少编辑权限。博客介绍的是当时已向列出的 Workspace 和 G Suite 客户开放的功能，具体权限和方案范围以原文为准。

[原文](https://workspaceupdates.googleblog.com/2020/10/lock-files-using-the-google-drive-api.html)
