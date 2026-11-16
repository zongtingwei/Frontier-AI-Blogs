---
article_id: 10b63a3c857b15e86fe2
source_content_hash: 574e1b0704d9fc39f4d43c81b08c34794a6c13323e673d725c01e1a7f2ddc251
generated_at: '2026-11-16T11:09:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 574e1b0704d9fc39f4d4
source_anchor: organizations can securely automate and programmatically manage their
  list of allowlisted domains
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:45+00:00'
  source_content_hash: 574e1b0704d9fc39f4d43c81b08c34794a6c13323e673d725c01e1a7f2ddc251
  reading_scope: full_text
---

# Allowlisted Domains API 正式发布

博客介绍 Google Workspace Allowlisted Domains API 正式发布。此前管理员需在 Admin 控制台手动管理允许域名列表，现在该 API 作为 Cloud Identity API 套件下的顶层资源，支持以编程方式安全自动化管理。功能包括增删查列（CRUD）操作和 List API 内的精确匹配过滤，可用于将外部协作限制到经验证的受信伙伴，降低数据外泄风险。

**阅读价值：**Workspace 管理员可据此编写脚本自动化维护信任域名边界，免去手动管理开销；需具备域名管理或域名允许列表管理权限，相关配置文档已在 Cloud Identity 文档中提供。

**证据与限制：**不支持经销商管理的流程；自 2026 年 8 月 19 日起逐步推送（最长15天）；适用于所有 Google Workspace 客户；终端用户无需任何设置或操作。

[原文](https://workspaceupdates.googleblog.com/2026/08/allowlisted-domains-api-now-generally-available.html)
