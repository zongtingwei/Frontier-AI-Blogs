# Claude Security 持续扫描代码并跟踪修复

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-21

博客介绍，Claude Security 当时改为随代码仓库变化持续扫描，无需人工启动，并持续跟踪每项发现直至修复，团队补充的上下文用于判断重要性。发现可通过 API 进入团队工具，产品也可作为 claude.ai 和 Claude Code 的 MCP connector 使用；新增角色权限控制可分别管理项目创建、查看及发现分诊。该版本当时面向 Claude Enterprise 客户公测，由管理员在控制台启用；符合条件的组织可连续两个月每月获最高 25,000 美元免费用量额度，适用于截至 2026 年 12 月 31 日的用量，须遵守完整条款。

### 用途

帮助安全团队规划持续扫描、工具接入、分诊权限及公测成本，而不是只依赖一次性扫描。

### 证据与限制

仅限当时的企业客户公测，额度有期限和条款；博客未给出漏洞检出率、误报率或修复效果验证。

[原文](https://claude.com/changelog/claude-security-continuous-scanning)
