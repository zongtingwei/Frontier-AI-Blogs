# Claude 每周更新：开发者恢复对话与工作流、管理员沙盒与连接器管控

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-12

博客介绍 2026 年 12 月 7–11 日的一批产品更新。开发者方面：Claude 桌面应用清空的编码对话可撤销恢复（含重启后），Claude Code 的 /workflows 支持按 `p` 恢复失败或中止的多代理工作流。管理员方面：可禁止用户添加沙盒外运行的命令；第三方部署（如 Amazon Bedrock）还可关闭其他应用中更改类操作的"Always allow"、更新防火墙 allowlist 以放行 Microsoft 365 连接器主机、调整托管连接器头部路由以保持登录可用，以及关闭 live artifacts。

### 用途

帮助开发者在误删对话或工作流中断后快速恢复现场，帮助管理员收紧沙盒豁免、连接器权限与企业防火墙配置，便于运维落地这些新控制项。

### 证据与限制

内容为当时官方 changelog 摘要，功能以博客发布时状态为准；部分变更（如连接器头部路由自 12 月 4 日起生效）需按官方文档核对具体操作步骤。

[原文](https://claude.com/changelog/also-shipped-december-7-2026)
