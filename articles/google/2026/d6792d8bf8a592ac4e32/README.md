# Drive Inventory Reporting 增强外部共享洞察字段

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-17

博客介绍 BigQuery 中的 Drive Inventory Reporting 新增外部共享字段，自动将直接权限、组成员关系和公开链接整合为清晰信号，管理员可区分人类用户、服务账号和已发布到网络的文件，并与 DLP 元数据交叉比对以优先处理高风险数据。功能默认关闭，需在管理控制台开启。

### 用途

管理员可快速识别 Drive 环境中的外部暴露面并排序整改优先级，无需手工解析复杂的权限结构。

### 证据与限制

仅限 Enterprise Standard/Plus、Education Standard/Plus、Frontline Plus、Enterprise Essentials Plus 和 Cloud Identity Premium；对大型 Google 群组，开启计算可能延长处理时间并影响报告交付排期。

[原文](https://workspaceupdates.googleblog.com/2026/08/enhanced-external-sharing-insights-now-available-in-Drive-Inventory-Reporting.html)
