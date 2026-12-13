# Claude Security 更新：持续扫描、修复追踪与 API/MCP 集成

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-21

博客介绍 Claude Security 公测版新增功能：连接 GitHub、GitLab 等 Git 仓库后先做基线扫描，再按风险和复杂度定期扫描代码变更；当修复代码合入后自动将发现标记为已修复，问题复现则重新打开。项目支持知识库和可编辑的威胁模型，用于调整严重性评级与攻击路径说明，并提供 API、Webhook、MCP 连接器（Claude.ai 与 Claude Code）及基于角色的访问控制。该版本以公开测试版面向 Claude Enterprise 客户开放，官方称公测以来数千家组织发现超一百万个漏洞，企业可在两个月内每月获得 25,000 美元免费使用额度，有效期至 2026 年 12 月 31 日。

### 用途

帮助安全团队了解该工具的持续扫描、修复状态跟踪、威胁模型自定义和 API/MCP 集成方式，可用于评估企业代码安全扫描方案或配置项目级扫描与访问控制。

### 证据与限制

内容来自 Anthropic 官方博客及客户自述引言，属产品宣传性质；漏洞数量和企业反馈未经独立验证；功能处于公测阶段，条款与可用性以官方帮助中心为准。

[原文](https://claude.com/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes)
