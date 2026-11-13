# 为前沿模型提供零数据留存

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-19

文章介绍 Private Safety Processing，旨在支持零数据留存（ZDR）的同时，跨相关交互识别潜在滥用模式，而不让 OpenAI 人员访问底层内容。ZDR 部署的内容留在客户控制的基础设施，另有由客户掌握密钥的 OpenAI 加密存储方案；系统仅返回有限安全信号，文首 2026 年 9 月更新说明当时已向 API 客户分阶段推出。

### 用途

帮助企业理解跨交互安全监测中的内容存放、密钥控制、人员访问与告警处理边界，为评估隐私需求和部署方案提供参考。

### 证据与限制

适用于符合条件的 API 客户，不能泛化为所有产品。ZDR 不代表客户侧不存内容或不进行自动分析；文章未提供完整技术实现或独立审计证据，分阶段推出也不代表全面开放。

[原文](https://openai.com/index/offering-zero-data-retention-for-frontier-models)
