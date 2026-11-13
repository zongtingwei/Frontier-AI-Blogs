# Qodo 借助 Claude 加快高质量代码交付

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Qodo 将 Claude 用于代码理解、测试生成、缺陷修复和拉取请求审查，重点应对 AI 代码快速增加带来的验证不足问题。官方案例报告，Qodo Merge 当时每季度处理约一百万个拉取请求，Qodo Command 曾进入 SWE Bench Verified 前五，并描述了发现复杂安全漏洞的客户案例。平台还生成代码变更说明及可直接采用的建议，帮助审阅者理解代码并检查工程规范。

### 用途

可供开发团队参考如何把 AI 接入测试与审查环节，并区分代码生成、代码库理解和质量验证的职责。

### 证据与限制

处理量属于业务规模指标，榜单名次属于特定基准表现，均不能直接证明生产缺陷率下降；文章未提供漏洞检测误报率、漏报率或审查周期缩短的对照数据。

[原文](https://claude.com/customers/qodo)
