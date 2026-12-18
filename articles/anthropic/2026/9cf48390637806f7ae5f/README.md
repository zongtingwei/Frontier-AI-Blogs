# 通过 Enterprise Frontier Safeguards 为客户提供零数据保留（公开测试版）

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-17

博客介绍在 Claude Platform 上构建产品的公司现可向符合条件的客户提供零数据保留（ZDR），公开测试版覆盖 Claude Fable 5.2 等模型。该功能依赖自动化安全监测，在客户或公司自控的基础设施上分析存储的数据以检测跨多次请求的滥用模式，Anthropic 和云服务商不保留数据、不经人工审查、不用于训练。公司可选择由客户或自己管理存储并审查 Safety Cases，为每位客户分配 User Profile，存储可用 Amazon S3 或 Google Cloud Storage。

### 用途

帮助在 Claude 上构建编码代理、分析工具、法律或金融产品的开发者了解 EFS ZDR 的架构保证、两种存储管理选项、User Profile 机制及各平台可用性，据此评估合规场景下的部署方式。

### 证据与限制

面向符合资格的公司和客户，资格要求需查阅官方文档；功能处于公开测试阶段，Microsoft Foundry 支持当时尚未上线；客户引述为银行、法律、金融等行业使用方的表态，非独立评测。

[原文](https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards)
