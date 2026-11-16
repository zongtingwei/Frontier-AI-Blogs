---
article_id: a2fd9c513503087b6f07
source_content_hash: 97a77fad5c629f8b7be49b4c0cc59350c963592116c9b6f48eeacc86d6ae83d8
generated_at: '2026-11-16T11:40:00+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 97a77fad5c629f8b7be4
source_anchor: Today, we’re expanding multi-party approvals to include domain-wide-delegation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:00+00:00'
  source_content_hash: 97a77fad5c629f8b7be49b4c0cc59350c963592116c9b6f48eeacc86d6ae83d8
  reading_scope: full_text
---

# 域范围委派操作纳入多方审批

Google Workspace 将 domain-wide-delegation 纳入多方审批保护。该功能允许管理员授予第三方应用访问用户数据的权限；启用保护后，相关变更需提交给超级管理员批准，超级管理员可在 Admin console 的 Security > Multi-party approval 中审核，并会收到请求或受保护操作尝试的邮件提醒。

**阅读价值：**适合为第三方应用访问 Workspace 数据增加双人复核，降低内部恶意行为、凭据泄露、误操作或授权过宽带来的数据外泄风险。

**证据与限制：**博客称功能当时面向所有 Workspace 客户，但仅适用于拥有至少两个超级管理员的合格客户；多方审批默认关闭，需要在管理控制台启用。

[原文](https://workspaceupdates.googleblog.com/2024/08/multi-party-approvals-for-domain-wide-delegation-actions.html)
