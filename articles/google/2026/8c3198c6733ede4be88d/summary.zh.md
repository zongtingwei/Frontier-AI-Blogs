---
article_id: 8c3198c6733ede4be88d
source_content_hash: 73b515cf8851382e08b10bc0719364309218052e4e20d3d7f850c355ad6e9cd8
generated_at: '2026-11-16T11:09:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 73b515cf8851382e08b1
source_anchor: restrict specific users or groups from creating spaces, while continuing
  to permit them to create
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:46+00:00'
  source_content_hash: 73b515cf8851382e08b10bc0719364309218052e4e20d3d7f850c355ad6e9cd8
  reading_scope: full_text
---

# Google Chat 新增细粒度空间创建限制

博客介绍 Google Chat 新增管理员设置，可限制特定用户或群组创建空间，同时仍允许其创建 1:1 私信和群组私信。此前 Chat 限制设置是单一开关，会禁用所有会话创建；现提供三档：不限制、仅限制空间创建、限制全部创建。博客称该功能适合教育机构、一线环境及外部供应商/承包商团队，使空间创建经由审批流程或管理员进行而不影响日常私信。

**阅读价值：**管理员可在域、组织单元（OU）和群组层级配置，路径为 Admin 控制台的 Apps > Google Workspace > Google Chat > Chat and space restrictions；被限制用户仅会发现创建空间选项被禁用。

**证据与限制：**自 2026 年 8 月 14 日起逐步推送（最长15天）；适用版本包括 Business Standard/Plus、Enterprise Starter/Standard/Plus、Education Fundamentals/Standard/Plus 及 Frontline Starter/Standard/Plus；终端用户无独立设置。

[原文](https://workspaceupdates.googleblog.com/2026/08/granular-space-creation-restrictions-now-available-in-Google-Chat.html)
