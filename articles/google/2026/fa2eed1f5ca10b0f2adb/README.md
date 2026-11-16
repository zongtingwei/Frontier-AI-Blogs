# Google Workspace 增量导出支持定期组织数据备份

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-26

博客介绍，管理员可将组织数据增量导出至自有 Google Cloud Storage 存储桶，并为 Gmail、Drive 和 Chat 按组织单位、群组或指定用户安排自动导出。方案结合每季度、半年或每年的全量基线备份与更频繁的增量备份，例如每3天导出最近5天的数据；官方称其可缩短完成时间、降低存储用量和成本，并支持更频繁的备份。

### 用途

为管理员设计分范围、分周期的备份计划提供具体参考，避免每次都重新导出全组织数据。

### 证据与限制

当时适用范围列为配备 Assured Controls 和 Assured Controls Plus 的 Enterprise Plus 客户；从2026年6月24日起扩展推出，可能超过15天。性能和成本收益为官方描述，未给出量化测试或恢复验证。

[原文](https://workspaceupdates.googleblog.com/2026/06/streamline-your-data-backups-with-incremental-exports-for-Google-Workspace.html)
