---
article_id: d87c2752850002db38c9
source_content_hash: ea5926408eb782228b729f7921dffede7e4b32aeb0ccb74869de3236bae431b6
generated_at: '2026-12-04T12:15:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ea5926408eb782228b72
source_anchor: Sensitivity label blocking is now generally available on the Enterprise
  plan
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:42+00:00'
  source_content_hash: ea5926408eb782228b729f7921dffede7e4b32aeb0ccb74869de3236bae431b6
  reading_scope: full_text
---

# 按敏感度标签阻断文件和邮件功能正式开放

博客介绍，Enterprise 计划的敏感度标签阻断功能已正式开放；组织可选择要阻断的 Microsoft Purview 标签，使 Claude 不读取带这些标签的 Microsoft 365 连接器文件和邮件，以及成员以组织账户登录时 Word、Excel、PowerPoint、Outlook 中的内容。该设置默认关闭，由 Owner 在“组织设置＞数据和隐私＞已阻断的敏感度标签”开启，并适用于以该 Microsoft 租户账户使用连接器的所有人，包括 Claude 组织外成员。

**阅读价值：**企业管理员可集中指定 Claude 不得读取的敏感度标签，作为 Microsoft 365 及办公应用接入场景的补充数据防护措施。

**证据与限制：**这是依赖 Microsoft 所报告标签的尽力过滤，未覆盖所有文件或界面，不能替代组织自身访问控制；部分组织不可用，包括已启用 HIPAA 的组织，具体未检查项目需查阅帮助中心。

[原文](https://claude.com/changelog/sensitivity-label-blocking-generally-available)
