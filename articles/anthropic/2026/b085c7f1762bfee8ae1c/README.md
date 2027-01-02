# Enterprise Frontier Safeguards：企业级前沿模型安全防护方案介绍

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-01

博客介绍 Anthropic 推出的 Enterprise Frontier Safeguards（EFS），将零数据保留（ZDR）与检测滥用的自动安全监控结合：监控所用活动数据可存储在客户自有的云账户（如 Amazon S3、Azure Blob Storage 或 Google Cloud Storage），使用客户自管加密密钥、访问策略与审计日志，检测到的异常信号直接发给客户，无需 Anthropic 人工审查。该方案与超过 100 家金融、医疗、制造、电信、法律、零售和公共部门客户及 AWS、Google Cloud、Microsoft Azure 合作开发，支持 Claude Code、Claude Enterprise、Claude Platform、Amazon Bedrock、Google 的 Agent Platform 和 Microsoft Foundry，计划当年秋季分阶段推出，Anthropic 不收取 EFS 费用。

### 用途

帮助受监管行业的企业在保留零数据保留隐私的同时获得跨会话、跨账户的滥用检测能力；安全、合规与采购团队可据此评估供应商审计、数据存储与人工审查流程是否满足内部监管要求，并了解各控制项均为可选启用、不影响模型行为、API 定价或速率限制。

### 证据与限制

内容为产品发布公告，EFS 在发布时尚未全面可用，仅在当年秋季分阶段推出，需通过表单申请访问；未提供具体检测结果、误报率或实际部署数据。博客自述的滥用检测能力（如检测进攻性网络或生物能力迹象、凭证泄露信号）为官方描述，未经独立验证；数据存储费用由客户的云服务商按资源正常计费。

[原文](https://www.anthropic.com/news/enterprise-frontier-safeguards)
