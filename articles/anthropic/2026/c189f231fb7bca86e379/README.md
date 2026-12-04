# 推理钩子支持提示到达 Claude 前的安全检查

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-05

博客介绍，企业可将 Claude 指向组织的 AI 安全服务器，使 claude.ai、Cowork 和 Claude Code 中受治理的提示先等待服务器的允许或拒绝判定，再进入 Claude，并沿用合规团队现有策略。请求经过签名，故障处理可配置，每次拒绝都会记入合规 Activity Feed。

### 用途

便于企业把现有数据防泄漏和合规策略接入多个 Claude 产品，在推理前统一拦截提示并留存拒绝记录。

### 证据与限制

该功能当时仅面向 Enterprise 组织测试，配置需要 Owner 或 Primary Owner 角色；博客未给出检查延迟、准确率或可用性数据。

[原文](https://claude.com/changelog/inference-hooks-beta)
