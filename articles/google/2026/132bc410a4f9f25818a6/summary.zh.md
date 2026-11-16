---
article_id: 132bc410a4f9f25818a6
source_content_hash: 516d7d0dc71bac61f5f0135d19bf0061e57eba1c69b490851a07082a54b99bcf
generated_at: '2026-11-16T11:09:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 516d7d0dc71bac61f5f0
source_anchor: review usage and audit data access in the security investigation tool
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:10+00:00'
  source_content_hash: 516d7d0dc71bac61f5f0135d19bf0061e57eba1c69b490851a07082a54b99bcf
  reading_scope: full_text
---

# Admin console 推出 Gemini Notebook 全面审计日志

Google Workspace 管理员现可在 Admin console 中访问 Gemini Notebook 的全面审计日志，涵盖笔记本可见性、用户身份、IP 地址和资源上下文等多类用户操作。日志可在安全调查工具和审计与调查工具中查看，也可导出至 BigQuery（默认关闭，需手动开启）。博客指出：审计日志存储遵循标准 Workspace 区域路由策略，但 Gemini Notebook 用户数据（笔记本、来源、聊天记录）为全球存储，暂不支持数据区域化。该功能2026年9月3日起逐步推出，面向可使用相关调查工具的客户。

**阅读价值：**帮助管理员审计组织内 Gemini Notebook 使用情况与数据访问，用于合规审查、了解协作模式和保护公司数据。

**证据与限制：**仅限能使用安全调查工具和审计与调查工具的 Workspace 客户；BigQuery 导出默认禁用；Gemini Notebook 用户数据不支持数据区域化。

[原文](https://workspaceupdates.googleblog.com/2026/08/introducing-comprehensive-audit-logs-for-Gemini-Notebook-in-the-Workspace-Admin-console.html)
