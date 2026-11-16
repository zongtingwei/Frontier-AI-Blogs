---
article_id: 2976c3a573af7ec5e39e
source_content_hash: 65959c75a2b60146f311a6447534feb1e8c76109a415d9951df83d39144d929c
generated_at: '2026-11-16T13:13:35+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 65959c75a2b60146f311
source_anchor: We’re adding the ability for admins to manually block or unblock
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:35+00:00'
  source_content_hash: 65959c75a2b60146f311a6447534feb1e8c76109a415d9951df83d39144d929c
  reading_scope: full_text
---

# 基础移动管理设备新增阻止访问功能

管理员现在可以手动阻止或解除阻止使用基础移动管理的 Android 和 iOS 设备上的移动应用访问组织 Google Workspace 数据，支持版本还可通过设备管理规则自动执行。此前基础管理只能擦除账号或从设备清单删除设备，不能像高级移动管理那样阻止应用访问数据。设备被阻止后，用户会退出所有 Google Workspace 移动应用，再次登录时会看到联系管理员的提示。

**阅读价值：**管理员可在发现设备风险、设备丢失或需要立即撤销访问时按设备阻止移动应用，作为基础管理下的临时访问控制措施。

**证据与限制：**基础管理只能逐台设备操作，不能像高级管理那样依据 Require Admin Approval 设置主动批量阻止。博客列出的支持范围为多个 Workspace Business、Essentials、Enterprise 版本及 G Suite Basic、Business、Education、Enterprise for Education 和 Nonprofits。

[原文](https://workspaceupdates.googleblog.com/2021/01/block-devices-basic-mobile-management.html)
