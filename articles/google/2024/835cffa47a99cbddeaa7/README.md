# Policy API 开放测试，用于审计 Workspace 安全设置

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-10-24

博客宣布 Policy API 开放测试，超级管理员可通过程序读取 Workspace 服务级设置、规则和部分 DLP 配置，从而集中查看安全与合规状态。首阶段 API 只读，覆盖身份验证、Chat、Classroom、Docs 和 Drive、Gmail、Groups、Marketplace、Meet、Sites、Takeout 等类别，并可读取 DLP 规则、检测器和管理员修改的系统告警。

### 用途

安全与合规团队可用 API 批量盘点配置，并将 Workspace 政策与 CISA 的安全基线进行对照。

### 证据与限制

当前仅支持读取；创建、更新和删除设置及 DLP 规则属于未来计划。使用者必须是超级管理员，博客未提供自动修复能力。

[原文](https://workspaceupdates.googleblog.com/2024/10/audit-security-settings-policy-api-open-beta.html)
