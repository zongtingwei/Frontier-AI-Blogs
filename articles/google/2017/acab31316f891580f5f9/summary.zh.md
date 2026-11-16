---
article_id: acab31316f891580f5f9
source_content_hash: 1353b93ff3f4ed6b5625a89f26b671e1e8a92ebddace709f6b18c55857eefc94
generated_at: '2026-11-16T12:43:52+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1353b93ff3f4ed6b5625
source_anchor: let anyone with the link view the file
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:52+00:00'
  source_content_hash: 1353b93ff3f4ed6b5625a89f26b671e1e8a92ebddace709f6b18c55857eefc94
  reading_scope: full_text
---

# Google Drive 改进与非 Google 账号第三方共享体验

博客介绍 Drive 将改进与非 Google 账号的共享体验：当域设置同时满足允许域外共享、允许向非 Google 账号发邀请、允许在网络上发布文件且 Access Checker 未选 Recipients only 四项条件时，共享对话框会出现“任何有链接的人都可查看”选项。选择该项后该文件将开启链接共享，第三方无需创建 Google 账号且无14天期限即可查看；“发送邀请”仍是其他文件的默认选项。

**阅读价值：**管理员可对照四项前提条件检查自身共享设置，预测该选项是否会在域内出现；用于解决外部承包商、供应商等无 Google 账号者无法及时查看共享文件的问题。

**证据与限制：**当时原流程下外部用户仅可预览14天或需在14天内创建 Google 账号；功能于2017年7月26日面向 Rapid Release 上线，Scheduled Release 两周后；面向所有 G Suite 版本的最终用户。

[原文](https://workspaceupdates.googleblog.com/2017/07/an-improved-third-party-sharing.html)
