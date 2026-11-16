---
article_id: f83f4e3db3f2274fb9ff
source_content_hash: 78f75520d96408f9dfee6ac4a0149bbc160cb9caa006f4060d4f401830b3b827
generated_at: '2026-11-16T11:51:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 78f75520d96408f9dfee
source_anchor: you can use Google Workspace Admin SDK Directory API to customize a
  per user language preference via the user create/update flow
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:50+00:00'
  source_content_hash: 78f75520d96408f9dfee6ac4a0149bbc160cb9caa006f4060d4f401830b3b827
  reading_scope: full_text
---

# 通过 Directory API 以编程方式设置用户语言

博客介绍 Google Workspace Admin SDK Directory API 可在创建或更新用户时设置单个用户的语言偏好。此前 Admin SDK 只能设置适用于所有用户的客户级语言，再由管理员或用户单独修改；新能力便于按用户规模化配置。

**阅读价值：**适合自动化用户开通或批量更新流程，为不同用户预设语言偏好，减少手动管理。

**证据与限制：**文章仅说明可设置用户语言偏好，没有列出支持的语言、字段示例或 API 调用限制。终端用户无直接影响，也无需采取行动。

[原文](https://workspaceupdates.googleblog.com/2021/12/use-api-to-set-user-language.html)
