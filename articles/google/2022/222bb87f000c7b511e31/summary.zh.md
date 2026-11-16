---
article_id: 222bb87f000c7b511e31
source_content_hash: 097e38430cea7d23f1ac3feb03fbbbd0d5c40a66bf6c6a4e69fbd4a1e37ef8e1
generated_at: '2026-11-16T11:51:37+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 097e38430cea7d23f1ac
source_anchor: This beta will apply your domain’s existing Drive DLP policies to files
  that your users submit to Google Forms
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:36+00:00'
  source_content_hash: 097e38430cea7d23f1ac3feb03fbbbd0d5c40a66bf6c6a4e69fbd4a1e37ef8e1
  reading_scope: full_text
---

# Google Forms 外部文件上传的数据防泄漏保护测试版

Google 推出测试版，使启用了 Drive 数据防泄漏政策的用户能够回答包含文件上传问题的外部 Google Forms。提交文件时会沿用域内现有 Drive DLP 规则，不需新增或修改规则；规则可执行阻止、警告或审计，违规提交可能被警告或拦截。

**阅读价值：**可让组织在不完全禁止外部文件上传表单的情况下，继续依据现有 DLP 政策控制信用卡号、个人身份信息等敏感数据的外发。

**证据与限制：**这是需要符合条件的管理员主动申请的测试版，博客未说明普遍可用时间。功能当时仅面向列出的 Enterprise Standard、Enterprise Plus、Education Fundamentals、Education Standard 和 Education Plus 客户，其他版本不可用。

[原文](https://workspaceupdates.googleblog.com/2022/04/beta-dlp-file-uploads-to-external-forms.html)
