---
article_id: 9368a9085f80141c699b
source_content_hash: 6194dae16c806cd685d3a4c9e94d5644b26f037e83fa37cd6d6a3e427d1cd014
generated_at: '2026-12-04T12:17:03+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 6194dae16c806cd685d3
source_anchor: so you can build retention and review on them alongside Cowork and
  Claude Code
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:02+00:00'
  source_content_hash: 6194dae16c806cd685d3a4c9e94d5644b26f037e83fa37cd6d6a3e427d1cd014
  reading_scope: full_text
---

# Microsoft 365 会话的 Compliance API 转录接口正式可用

博客说明，Compliance API 的本地会话端点已面向 Excel、PowerPoint、Word 和 Outlook 中的 Claude for Microsoft 365 会话正式可用，可与 Cowork 和 Claude Code 一并用于构建留存与审查。若要根据活动记录中的 ID 查询姓名，需使用具备 `read:compliance_user_data` 权限范围的 Compliance Access Key。

**阅读价值：**合规团队可将 Microsoft 365 办公会话纳入统一的记录留存和审查系统，并通过受权限控制的密钥把活动 ID 解析为用户姓名。

**证据与限制：**正式可用的范围是所列 Microsoft 365 应用会话的本地会话端点；姓名查询要求特定访问密钥和权限范围，博客未说明其他会话类型、字段、留存策略或区域适用性。

[原文](https://claude.com/changelog/compliance-api-microsoft-365-out-of-beta)
