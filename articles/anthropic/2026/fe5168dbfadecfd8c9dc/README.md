# Claude Code Security：面向防御者的代码安全扫描能力

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-20

博客介绍 Claude Code Security，一个集成于网页版 Claude Code 的安全扫描功能，现以有限研究预览形式向 Enterprise 和 Team 客户开放，开源维护者可申请加速访问。与基于已知模式的静态分析不同，它模拟安全研究员的方式理解代码交互和数据流向，发现业务逻辑缺陷和访问控制问题等复杂漏洞。每个发现经多阶段自我验证过滤误报，附严重程度和置信度评分及建议补丁，修复须由开发者人工批准。

### 用途

了解该工具与传统规则式静态分析的区别、多阶段验证流程和人工审批机制；安全团队可据此评估其发现复杂漏洞的能力，开源维护者可申请免费加速访问。

### 证据与限制

该功能处于有限研究预览阶段，仅面向 Enterprise 和 Team 客户。官方报告称团队用 Claude Opus 4.6 在生产开源代码库中发现超过 500 个漏洞，但相关漏洞仍在分类和负责任披露流程中；工具自报的误报过滤效果缺乏独立验证。

[原文](https://www.anthropic.com/news/claude-code-security)
