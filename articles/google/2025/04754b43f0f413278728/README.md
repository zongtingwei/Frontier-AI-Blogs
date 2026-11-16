# Google Drive 资产清单支持每日导出至 BigQuery 公开测试

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-28

博客介绍 Drive Inventory reporting 在原有每周导出之外新增每日导出至 BigQuery，并以公开测试形式开放；管理员可分析数据分类、访问和使用情况，辅助识别安全风险与合规检查。功能当时默认关闭，可在网域层面启用，已配置每周导出的客户可在“Export Schedule”中改选 Daily，终端用户不受影响。

### 用途

为管理员提供提高资产清单更新频率的配置方法，可用于更频繁地检查数据访问和分类变化。

### 证据与限制

须为 Google Cloud 项目配置结算，BigQuery 存储与查询产生费用；当时限 Enterprise Standard/Plus、Frontline Plus、Education Standard/Plus、Enterprise Essentials Plus 和 Cloud Identity Premium。原文未验证风险识别效果，也不保证合规结果；公开测试状态属于历史信息。

[原文](https://workspaceupdates.googleblog.com/2025/08/daily-exports-for-google-drive.html)
