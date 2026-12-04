# 按敏感度标签阻断文件和邮件功能正式开放

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-02

博客介绍，Enterprise 计划的敏感度标签阻断功能已正式开放；组织可选择要阻断的 Microsoft Purview 标签，使 Claude 不读取带这些标签的 Microsoft 365 连接器文件和邮件，以及成员以组织账户登录时 Word、Excel、PowerPoint、Outlook 中的内容。该设置默认关闭，由 Owner 在“组织设置＞数据和隐私＞已阻断的敏感度标签”开启，并适用于以该 Microsoft 租户账户使用连接器的所有人，包括 Claude 组织外成员。

### 用途

企业管理员可集中指定 Claude 不得读取的敏感度标签，作为 Microsoft 365 及办公应用接入场景的补充数据防护措施。

### 证据与限制

这是依赖 Microsoft 所报告标签的尽力过滤，未覆盖所有文件或界面，不能替代组织自身访问控制；部分组织不可用，包括已启用 HIPAA 的组织，具体未检查项目需查阅帮助中心。

[原文](https://claude.com/changelog/sensitivity-label-blocking-generally-available)
