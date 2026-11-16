---
article_id: cb8a4826319667dbd296
source_content_hash: 1ed62f3b38e1e7115838fc370a2e319bba8c8594a72700a3c5af302db9ef675d
generated_at: '2026-11-16T12:54:01+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1ed62f3b38e1e7115838
source_anchor: If a user outside of your domain views or takes action on a document
  explicitly shared with them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:01+00:00'
  source_content_hash: 1ed62f3b38e1e7115838fc370a2e319bba8c8594a72700a3c5af302db9ef675d
  reading_scope: full_text
---

# Google Drive 审计日志和 Reports API 增强

Google 改进了 Admin console 的 Drive 审计日志和 Reports API。域外用户访问或操作明确共享给个人或特定群组的文件时，日志会显示该用户及事件；对公开链接文件的域外操作则记录为匿名编辑事件。Reports API 还新增创建、编辑、查看和移入回收站等用户行为聚合统计。前两项功能仅面向 Google Apps Unlimited 和 Google Apps for Education 客户。

**阅读价值：**管理员可用更具体的共享文件事件追踪外部访问，并通过 API 汇总组织内 Drive 使用行为。

**证据与限制：**外部用户身份显示和公开链接事件增强仅限文中列出的两个版本；新增聚合指标只能通过 Reports API 获取，且博客未说明数据保留期或精度。

[原文](https://workspaceupdates.googleblog.com/2016/09/better-google-drive-auditing-and.html)
