---
article_id: 8562198e480fc0cae69f
source_content_hash: ea92866b3a61a89a362811fbc8019508471877da57db73b223c2046e6c65d106
generated_at: '2026-12-17T05:36:45+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ea92866b3a61a89a3628
source_anchor: It compares your organization's Claude settings with Anthropic's recommended
  configuration.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:44+00:00'
  source_content_hash: ea92866b3a61a89a362811fbc8019508471877da57db73b223c2046e6c65d106
  reading_scope: full_text
---

# Claude Enterprise 安全中心覆盖 Microsoft 365 控件

Claude Enterprise 安全中心当时新增 Excel、Word、PowerPoint 和 Outlook 中 Claude 的安全控制项，可与组织其他 Claude 设置一起审阅，并对照 Anthropic 推荐配置。入口为 Organization settings > Security posture，内容涵盖访问权限、跨 Office 应用工作、代码执行及 Microsoft Purview 敏感度标签。

**阅读价值：**管理员可在统一位置检查 Claude for Microsoft 365 的权限与功能配置，并发现其与推荐设置的差异。

**证据与限制：**公告描述的是设置展示和配置对比，未说明会自动修复偏差，也未提供这些控件降低安全风险的独立验证。

[原文](https://claude.com/changelog/security-center-covers-microsoft-365)
