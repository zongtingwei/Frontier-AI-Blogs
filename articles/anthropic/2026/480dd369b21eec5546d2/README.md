# Claude Enterprise 安全功能更新：安全中心、推理钩子与集中管理

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-05

博客介绍 Claude Enterprise 新增面向安全团队的可见性与控制功能：安全中心可将聊天、Cowork 和 Claude Code 的设置与 Anthropic 推荐配置对比并导出报告；inference hooks（prompt hooks 和 pre-tool-call hooks）已正式可用，可将提示和工具调用送入企业自有数据安全工具检查；集中管理提供 admin.claude.com 统一管理控制台，支持多身份提供商和父组织角色。另有 Admin API 成员强制登出、自助 IP 白名单、阻止受管设备上的个人 Claude 账户，以及可在 Cowork 本地虚拟机内运行 EDR 传感器（检测模式，不阻断）。

### 用途

企业安全与 IT 管理员可据此了解各功能的具体用途、配置入口和可用状态（beta 或正式可用），用于评估部署安全审计、DLP 策略接入和设备管控方案。

### 证据与限制

多数功能处于 beta（安全中心、成员登出、IP 白名单、Claude Desktop 管理设置、EDR 集成）；安全中心仅为基于 Anthropic 推荐的指导，非合规认证或保证；EDR 仅覆盖用户本地虚拟机，不覆盖云端 Cowork 会话，传感器只检测不阻断；集中管理设置完成后不可撤销。

[原文](https://claude.com/resources/articles/claude-enterprise-security-updates)
