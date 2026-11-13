# 为安全团队增强 Claude Enterprise 的可见性与控制能力

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-05

文章介绍当时 Claude Enterprise 的安全与管理更新，包括配置安全中心、提示词及工具调用检查钩子、跨组织管理，以及会话注销、IP 白名单和桌面账户限制。安全中心对照官方建议展示配置并支持审查报告；本地 Cowork 与统一版 Claude 的虚拟机还可运行受支持的 EDR 传感器，将活动报告至企业安全控制台，其中多项功能当时仍处于 beta。

### 用途

帮助安全团队梳理配置审计、身份管理、数据检查和终端监测各自覆盖的环节，明确企业部署所需控制。

### 证据与限制

安全中心不构成合规认证；EDR 仅检测、不阻断，且不覆盖云端 Cowork 会话。注销不会终止 API 密钥、已运行的云会话或定时任务。

[原文](https://claude.com/resources/articles/claude-enterprise-security-updates)
