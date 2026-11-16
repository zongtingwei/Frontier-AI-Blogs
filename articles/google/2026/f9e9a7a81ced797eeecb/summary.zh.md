---
article_id: f9e9a7a81ced797eeecb
source_content_hash: b84f3de1ca516f8555bf51142ab51dbab247c6e269193163ee7e9accd2c3009b
generated_at: '2026-11-16T11:33:52+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b84f3de1ca516f8555bf
source_anchor: Google Meet Audit event logging for endpoints will now also include
  the permission type
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:52+00:00'
  source_content_hash: b84f3de1ca516f8555bf51142ab51dbab247c6e269193163ee7e9accd2c3009b
  reading_scope: full_text
---

# Google Meet 审计日志新增入会权限与授权人记录

博客介绍，Google Meet 终端审计事件新增准许入会所使用的权限类型。对于申请加入的用户，日志还记录哪位参会者批准其入会；对于通过委派身份验证加入客户端加密会议的会议室硬件，则记录登录并授予访问权限的用户。公告面向所有 Google Workspace 客户，计划于2026年3月2日起在快速发布与定期发布域全面推出，功能可见需1至3天。

**阅读价值：**管理员可据此追溯参会者及会议室设备的入会授权来源，为会议访问审计和异常排查提供更具体的记录。

**证据与限制：**额外授权人信息仅针对文中列出的终端情形；公告未提供日志完整性、安全效果或实际部署结果的验证。

[原文](https://workspaceupdates.googleblog.com/2026/02/improved-join-permission-logging-for-Meet-audit-events.html)
