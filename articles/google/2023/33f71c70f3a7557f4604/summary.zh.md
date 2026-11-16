---
article_id: 33f71c70f3a7557f4604
source_content_hash: e4c573a00778682541c2d17bfd4e659c0cd21b714818be88d8a064b22cd1673f
generated_at: '2026-11-16T12:44:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e4c573a00778682541c2
source_anchor: Currently, when admins make a policy change that results in an app
  going from unmanaged to managed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:49+00:00'
  source_content_hash: e4c573a00778682541c2d17bfd4e659c0cd21b714818be88d8a064b22cd1673f
  reading_scope: full_text
---

# 托管 iOS 设备政策违规的宽限期调整

官方报告说明，管理员把应用从非托管改为托管后，如果检测到政策违规，用户目前有 24 小时完成合规；调整后将改变宽限期的部分运行方式，以提高合规性并减少规避空间。若托管应用不满足管理员设定的访问政策，应用对 Google Workspace 数据的访问会被停用，直到用户完成必要步骤。

**阅读价值：**管理员可用这项说明规划 iOS 应用托管切换、通知用户并检查敏感 Workspace 数据的访问保护；终端用户可据此了解违规后需要采取的合规操作。

**证据与限制：**原文没有列出调整后宽限期的具体时长或完整规则，仅说明其运行组件会调整。适用范围限于列出的 Google Workspace 和 Cloud Identity Premium 客户，实际访问还取决于管理员配置。

[原文](https://workspaceupdates.googleblog.com/2023/12/updated-grace-period-for-managed-ios-device-policy-violations.html)
