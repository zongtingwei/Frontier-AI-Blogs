---
article_id: 0116c239e47cb620a7f6
source_content_hash: aa76c9fa8f6fe941770ce8127d58b4646168ccab4db839a88d9b47582e5b612f
generated_at: '2026-11-16T12:56:39+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: aa76c9fa8f6fe941770c
source_anchor: Add-ons can now programmatically create and manage these installable
  triggers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:39+00:00'
  source_content_hash: aa76c9fa8f6fe941770ce8127d58b4646168ccab4db839a88d9b47582e5b612f
  reading_scope: full_text
---

# Google Docs 和 Sheets 插件支持可安装触发器

Google Docs 和 Sheets 插件现在可以通过程序创建和管理可安装的 Apps Script 触发器。Sheets 插件支持 change、edit、open 和 form-submit，Docs 插件新增 open 触发器，因此可响应表单提交、单元格编辑等操作；博客以 Yet Another Mail Merge 自动发信为例。

**阅读价值：**适合为插件接入用户操作事件、表单自动化、授权调用和邮件处理流程。

**证据与限制：**插件中的可安装触发器行为与普通触发器略有不同，博客特别提示不会发送“Summary of failures”邮件；具体限制需查看当时文档。

[原文](https://workspaceupdates.googleblog.com/2014/10/installable-triggers-in-add-ons-for.html)
