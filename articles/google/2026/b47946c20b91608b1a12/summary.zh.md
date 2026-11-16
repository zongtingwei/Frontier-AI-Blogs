---
article_id: b47946c20b91608b1a12
source_content_hash: 147adaf72e869f8fb52b99a9bd2f561f3d769f9cd0f08cfbb76adb8d26e0a560
generated_at: '2026-11-16T11:33:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 147adaf72e869f8fb52b
source_anchor: Users can now predict future sales, demand volume, or other key business
  metrics
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:39+00:00'
  source_content_hash: 147adaf72e869f8fb52b99a9bd2f561f3d769f9cd0f08cfbb76adb8d26e0a560
  reading_scope: full_text
---

# Connected Sheets 接入 BigQuery ML 与 TimesFM 数据预测

博客介绍，Connected Sheets 利用 BigQuery ML 和 TimesFM，让用户直接在 Sheets 中预测销售、需求等指标，无需编写 SQL、Python 或自行训练模型。用户可基于已有 BigQuery 数据集或自定义查询设置预测跨度和置信区间，按地区或产品等维度同时预测多条时间序列；单条序列会自动生成历史数据与预测对照图。

**阅读价值：**为业务人员提供表格内的预测配置入口，可用于分地区、分产品的销售或需求规划参考。

**证据与限制：**官方称 TimesFM 预训练使用了数十亿真实数据点，但未提供该功能的准确率、对照评测或具体业务验证，预测不代表已发生的结果。当时宣布面向所有 Workspace 客户和个人 Google 账户用户，数据入口依赖 BigQuery 数据集或查询。

[原文](https://workspaceupdates.googleblog.com/2026/02/forecast-data-in-connected-sheets-BigQueryML-TimesFM.html)
