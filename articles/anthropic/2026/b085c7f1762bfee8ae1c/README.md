# Anthropic 宣布企业级前沿安全防护方案 EFS

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-01

Anthropic 官方博客宣布推出 Enterprise Frontier Safeguards（EFS），结合零数据保留（ZDR）与滥用检测监控能力。EFS 将用于监控的活动数据存储在客户自己控制的云基础设施（如 Amazon S3、Azure Blob Storage、Google Cloud Storage）中，使用客户自管加密密钥和访问策略；自动监控系统检测跨会话和账户的严重滥用信号并直接发送给客户，无需 Anthropic 人工审查。该方案由超过 100 家行业客户参与设计，计划当年秋季起分阶段推出，Anthropic 不额外收费。

### 用途

帮助了解受监管企业如何在数据隐私与跨时间、跨账户滥用检测之间取得平衡，以及企业级 AI 安全监控的典型设计思路：客户自管存储、自动化审查、监控信号交由客户处置。

### 证据与限制

内容为 Anthropic 官方产品公告，属于当时发布计划（分阶段推出），实际可用性、支持平台范围与价格细节以官方后续说明为准；滥用检测仅限官方自述的自动化信号识别，未提供检出率等量化效果数据。

[原文](https://www.anthropic.com/news/enterprise-frontier-safeguards)
