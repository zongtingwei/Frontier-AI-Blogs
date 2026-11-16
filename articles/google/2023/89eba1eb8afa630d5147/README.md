# Connected Sheets for BigQuery 提高结果行数上限

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-09-08

Connected Sheets 将 BigQuery 数据透视表结果上限从 30,000 行提高到 50,000 行，数据提取结果上限从 25,000 行提高到 50,000 行。博客还说明，创建透视表、删除提取、剪切复制粘贴、插入行和删除列等操作进行了性能改进。

### 用途

适合在 Google Sheets 中分析 BigQuery 更大规模的查询结果，并通过提取编辑器把行数上限调整到不超过 50,000 行。

### 证据与限制

用户必须已配置 BigQuery、拥有相关表或视图访问权，并具备使用 Connected Sheets、透视表和提取的权限。提取默认上限仍为 25,000 行；博客描述的是 2023 年逐步推出的上限。

[原文](https://workspaceupdates.googleblog.com/2023/09/increased-row-limits-in-connected-sheets.html)
