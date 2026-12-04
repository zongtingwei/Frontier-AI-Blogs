# Microsoft 365 会话的 Compliance API 转录接口正式可用

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-24

博客说明，Compliance API 的本地会话端点已面向 Excel、PowerPoint、Word 和 Outlook 中的 Claude for Microsoft 365 会话正式可用，可与 Cowork 和 Claude Code 一并用于构建留存与审查。若要根据活动记录中的 ID 查询姓名，需使用具备 `read:compliance_user_data` 权限范围的 Compliance Access Key。

### 用途

合规团队可将 Microsoft 365 办公会话纳入统一的记录留存和审查系统，并通过受权限控制的密钥把活动 ID 解析为用户姓名。

### 证据与限制

正式可用的范围是所列 Microsoft 365 应用会话的本地会话端点；姓名查询要求特定访问密钥和权限范围，博客未说明其他会话类型、字段、留存策略或区域适用性。

[原文](https://claude.com/changelog/compliance-api-microsoft-365-out-of-beta)
