# Claude Enterprise Analytics API 增加费用报告

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-07

博客介绍，Claude Enterprise Analytics API 当时可返回 token 用量和美元费用，用于仪表板、CSV 导出及月账单之外的支出追踪，并接入分摊、BI 或发票核对。user_usage_report 和 user_cost_report 按用户展示，usage_report 和 cost_report 展示随时间变化的总量；接口面向按用量计费的 Claude Enterprise 组织，处于测试阶段，席位套餐的费用数据仅含额外用量。Primary Owner 需在 API 访问设置中开启权限，并创建带 read:analytics 范围的密钥。

### 用途

企业可按用户或时间汇总用量和费用，将数据送入内部计费分摊、商业智能及发票核对流程。

### 证据与限制

当时为测试版且面向按用量计费组织；席位套餐不包含完整席位成本，仅报告额外用量费用，并需 Primary Owner 配置访问。

[原文](https://claude.com/changelog/analytics-api-cost-beta)
