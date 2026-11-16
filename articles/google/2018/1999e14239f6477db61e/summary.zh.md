---
article_id: 1999e14239f6477db61e
source_content_hash: 335e545f035403a51a1c085e883ebfeedae8e5a7f9a296250f7ba9c2a7a97cb3
generated_at: '2026-11-16T13:19:06+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 335e545f035403a51a1c
source_anchor: Admins can already see which passwords in their domain are weak; enabling
  this setting will allow admins
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:19:05+00:00'
  source_content_hash: 335e545f035403a51a1c085e883ebfeedae8e5a7f9a296250f7ba9c2a7a97cb3
  reading_scope: full_text
---

# 增强密码控制以提高安全性

博客介绍 G Suite 管理员可在 Password management 中启用更严格的密码策略，包括强制弱密码用户修改密码、设置密码长度和强度要求的生效时机、按天数提示用户更换密码，以及禁止重复使用旧密码。强密码要求默认关闭，长度和强度策略默认在用户下次修改密码时执行；博客建议不确定时将定期更换设为 Never，并保持禁止密码复用。

**阅读价值：**可用于配置域级密码策略，针对弱密码、密码复用和策略生效时间进行管理，并将原有最小和最大长度设置集中到新的密码管理区域。

**证据与限制：**这些是管理员可配置的策略，不是对实际安全提升的实测结果；博客未提供攻击防护数据，也没有说明强制定期更换密码的普适收益。

[原文](https://workspaceupdates.googleblog.com/2018/11/advanced-password-controls-for-gsuite.html)
