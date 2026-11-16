---
article_id: 4db5d894cc73e7cc2e22
source_content_hash: 1532fb568820ffea0d8243ebc616e31477eee3da2709294c03cd8d934d6c4034
generated_at: '2026-11-16T11:30:59+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1532fb568820ffea0d82
source_anchor: Previously, this rule only triggered alerts when a super admin’s password
  was changed.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:30:58+00:00'
  source_content_hash: 1532fb568820ffea0d8243ebc616e31477eee3da2709294c03cd8d934d6c4034
  reading_scope: full_text
---

# Workspace 密码重置告警扩展至所有管理员角色

博客宣布，告警中心将原先仅针对超级管理员的密码重置告警扩展为覆盖组织内所有管理员角色的告警，以扩大特权账号变更的监控范围。新规则默认开启并自动替换旧规则，原有自定义收件人设置会保留，管理员无需另行启用，终端用户也没有相关设置或影响；当时面向全部 Workspace 客户，自2026年6月22日起逐步推出，最多15天可见。

**阅读价值：**可帮助安全运维团队将普通管理员账号的密码重置纳入既有告警处理流程，并沿用原有通知收件人配置。

**证据与限制：**原文介绍的是告警覆盖范围变化，未提供识别账号入侵的准确率、响应时间改善数据或阻止未授权变更的证据。

[原文](https://workspaceupdates.googleblog.com/2026/06/enhanced-security-monitoring-with-expanded-Admin-password-reset-alerts.html)
