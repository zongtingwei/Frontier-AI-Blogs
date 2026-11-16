---
article_id: 888400cdd122c0ef75eb
source_content_hash: ca3ca2ccdb3fe06d75a757c057eb42b23b544d46c541a250ea9350f76e41b9b9
generated_at: '2026-11-16T12:55:51+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ca3ca2ccdb3fe06d75a7
source_anchor: We are now adding view event support to the Drive audit logs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:55:51+00:00'
  source_content_hash: ca3ca2ccdb3fe06d75a757c057eb42b23b544d46c541a250ea9350f76e41b9b9
  reading_scope: full_text
---

# Google Drive 审计日志新增查看事件支持

博客介绍当时面向 Google Apps Unlimited 客户的 Drive 审计日志（通过 Reports API 和管理控制台 Audit 部分访问）新增了 view（查看）事件支持，覆盖 Google 与非 Google 文件格式的文件查看行为。管理员可对查看事件进行过滤，并结合文档名、用户名和时间戳等其他筛选条件。

**阅读价值：**帮助管理员了解当时审计日志新增的查看事件能力，用于排查文件访问记录和配置报表过滤。

**证据与限制：**功能仅限当时 Google Apps Unlimited 客户；博客为2014年产品发布公告，仅概述功能范围，不含使用数据或后续变更说明。

[原文](https://workspaceupdates.googleblog.com/2014/08/view-event-support-in-google-drive.html)
