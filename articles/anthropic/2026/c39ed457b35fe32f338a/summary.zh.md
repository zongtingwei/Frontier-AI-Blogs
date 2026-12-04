---
article_id: c39ed457b35fe32f338a
source_content_hash: aff03ac8d8a0e4e613397c97187a912ac5bd713a0211e9d67ab0f9569c4ad971
generated_at: '2026-12-04T12:17:12+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: aff03ac8d8a0e4e61339
source_anchor: 1Password fills the login or one-time code outside Claude's view, and
  access ends when the task does.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:12+00:00'
  source_content_hash: aff03ac8d8a0e4e613397c97187a912ac5bd713a0211e9d67ab0f9569c4ad971
  reading_scope: full_text
---

# 1Password 审批 Claude 浏览器任务登录

博客介绍，Claude 当时在浏览器任务中可使用用户的 1Password 登录信息，避免任务停在登录页。遇到登录时，1Password 显示所请求的项目，用户可通过生物识别批准、更换或拒绝；登录信息或一次性验证码在 Claude 视野之外填写，访问权限随任务结束。

**阅读价值：**在减少登录中断的同时，让用户保留逐项授权控制，并降低凭据直接暴露给 Claude 的范围；连接入口为设置中的 Connectors。

**证据与限制：**该集成当时是 macOS 版 Claude Desktop 配合 Claude in Chrome 的测试功能，面向 Pro、Max、Team 和 Enterprise；还需安装并设置所需应用和扩展，团队及企业套餐须先由 Owner 或 Primary Owner 启用。

[原文](https://claude.com/changelog/1password-for-claude)
