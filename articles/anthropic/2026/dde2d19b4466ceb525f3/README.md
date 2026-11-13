# 通过 Compliance API 审计 Claude Platform 活动

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-30

文章介绍当时 Claude Platform 的 Compliance API，管理员可按时间、用户或 API 密钥获取组织审计日志，并接入现有合规系统。日志覆盖访问权限与配置变更、登录退出，以及文件和技能等资源操作，但不记录用户与模型的交互或模型活动。功能需联系客户团队启用，日志从启用时开始积累，也可在同一父组织下汇总平台与 Enterprise 活动。

### 用途

适合安全和合规团队规划日志接入、事件筛选及组织级审计，提前明确可观测范围和启用时间。

### 证据与限制

不提供启用前的历史记录，也不包含推理活动；获取审计日志本身不等于满足特定行业的全部合规要求。

[原文](https://claude.com/resources/articles/claude-platform-compliance-api)
