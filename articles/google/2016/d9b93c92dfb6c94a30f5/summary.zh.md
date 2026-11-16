---
article_id: d9b93c92dfb6c94a30f5
source_content_hash: 8a8a6d97f5fc824f3f17ec0072960a70567f10e50f96981ea67cac74cfd99b32
generated_at: '2026-11-16T12:53:44+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8a8a6d97f5fc824f3f17
source_anchor: Google Apps Directory Sync will be known as Google Cloud Directory
  Sync
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:43+00:00'
  source_content_hash: 8a8a6d97f5fc824f3f17ec0072960a70567f10e50f96981ea67cac74cfd99b32
  reading_scope: full_text
---

# Google Cloud Directory Sync v4.4.19 更名并发布多项修复

博客介绍，随 2016 年 9 月 Google Cloud 品牌发布，Google Apps Directory Sync 更名为 Google Cloud Directory Sync（GCDS）。v4.4.19 版本的新特性包括界面仅显示当前域名类型支持的同步功能、改用 Java JRE v1.8（默认 HTTPS 使用 TLS v1.2）以及更新的 EULA；修复涵盖首次同步时群组成员正确添加、账户默认密码正确配置、SMTP 测试报错信息改进、随机密码仅在首次同步设置等多项问题。

**阅读价值：**帮助管理员了解 GCDS 更名后的版本变更，评估是否升级以获得 TLS v1.2 及多项同步修复。

**证据与限制：**仅限管理员使用，官方标注需管理员操作；修复效果以该版本实际表现为准。

[原文](https://workspaceupdates.googleblog.com/2016/10/google-cloud-directory-sync-v4419-new.html)
