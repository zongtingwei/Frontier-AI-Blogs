# Connected Sheets 提升 BigQuery 数据透视表容量并支持明细下钻

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-30

博客介绍了基于 BigQuery 的 Connected Sheets 数据透视表两项更新：行容量从10万增至20万，并支持从汇总值下钻到组成该值的明细记录。用户双击单元格或右键选择“Show details”，即可创建针对相关记录预配置的数据提取；当时计划自2025年10月30日起逐步推出，功能可见性最长需15天。

### 用途

可在单个数据透视表中查看更大的 BigQuery 数据视图，并追查汇总指标对应的底层记录。

### 证据与限制

更新针对 BigQuery 支持的数据透视表，使用者须具备相应 BigQuery 权限。当时公布的覆盖范围包括所有 Workspace 客户、Workspace Individual 订阅者和个人 Google 账号；原文未报告性能测试结果。

[原文](https://workspaceupdates.googleblog.com/2025/10/powerful-pivot-tables-connected-sheets.html)
