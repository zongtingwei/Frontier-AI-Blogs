# Google Drive 事件 API 开放开发者公共预览

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-07

博客介绍 Google Drive 接入 Workspace Events API，开发者可订阅 Drive 项目，并通过 Cloud Pub/Sub 接收资源变更通知。预览支持文件添加或移动至文件夹及共享云端硬盘、编辑或上传新修订版本、移入或移出回收站，以及访问申请创建或解决等事件；官方将其描述为比既有 watch 方法更可靠、功能更丰富的接收方式。

### 用途

可用于设计文件变更触发的自动化流程，并评估从 files.watch、changes.watch 迁移到事件订阅的方案。

### 证据与限制

当时属于开发者公共预览，必须加入 Workspace Developer Public Preview 计划；公告覆盖所有 Workspace 客户和 Individual 订阅者，但未提供可靠性对比测试或交付保证。

[原文](https://workspaceupdates.googleblog.com/2025/07/google-drive-events-api-now-available.html)
