---
article_id: 241b115a6b0cf318f08a
source_content_hash: c3c7b1256fa6f678ca855f2eccddb750108b8b2de3a70e72b4ec7cabe1e5f954
generated_at: '2026-11-16T12:45:04+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c3c7b1256fa6f678ca85
source_anchor: Enabling the Require enrollment privilege policy for your organization
  will require any user attempting to provision a new device
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:03+00:00'
  source_content_hash: c3c7b1256fa6f678ca855f2eccddb750108b8b2de3a70e72b4ec7cabe1e5f954
  reading_scope: full_text
---

# Google Meet 硬件新增注册权限与管理命名调整

博客介绍了“Enroll Google Meet hardware”管理员权限，以及可强制要求具备该权限的用户注册新设备；未具备权限时，设备设置阶段会被阻止且不会消耗许可证。管理控制台还将“Chromebox for meetings”统一改称“Google Meet hardware”，并把设备设置合并为单一标签页。

**阅读价值：**管理员可用它限制谁能注册新 Meet 硬件、避免未授权注册消耗许可证，并通过统一命名和设置布局简化管理。

**证据与限制：**权限和强制策略只能应用于整个组织，不能按群组或组织单位设置；只影响未来设备，不影响已成功配置的设备。功能面向拥有 Meet 硬件许可证的 Workspace 客户。

[原文](https://workspaceupdates.googleblog.com/2021/07/new-enrollment-privilege-google-meet-hardware.html)
