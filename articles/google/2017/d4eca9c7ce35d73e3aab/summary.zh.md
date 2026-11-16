---
article_id: d4eca9c7ce35d73e3aab
source_content_hash: 803c412925f8110808d005ce9244974f62ede6fcb74a20ab8cfd3ed6dfbb44c1
generated_at: '2026-11-16T12:43:07+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 803c412925f8110808d0
source_anchor: view all personal Google Accounts with email addresses that match the
  G Suite email addresses
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:06+00:00'
  source_content_hash: 803c412925f8110808d005ce9244974f62ede6fcb74a20ab8cfd3ed6dfbb44c1
  reading_scope: full_text
---

# G Suite 推出非托管用户转移工具以处理冲突账号

博客介绍 G Suite 新推出 Transfer tool for unmanaged users，管理员可查看与组织 G Suite 邮箱地址相同的个人 Google 账号，发送邮件请求对方将个人账号转为 G Suite 账号，并查看请求状态或取消请求。若员工接受，管理员获得其数据访问和管理权限；若拒绝或忽略，为其创建新 G Suite 账号时对方需用其他邮箱重命名个人账号，个人账号数据仍由本人独占控制。操作需手动进行，可批量发送、取消请求和下载状态，但当时尚无 API 批量接口。

**阅读价值：**帮助管理员在迁移到 G Suite 前识别并处理域名冲突账号，避免账号冲突问题，指导转移或重命名流程。

**证据与限制：**仅限管理员使用，适用于所有 G Suite 版本，扩展发布（可能超过15天可见）；批量操作当时不支持 API，功能表述基于博客发布时。

[原文](https://workspaceupdates.googleblog.com/2017/02/resolve-conflicting-accounts-with-new.html)
