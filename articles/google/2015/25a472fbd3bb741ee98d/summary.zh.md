---
article_id: 25a472fbd3bb741ee98d
source_content_hash: 0ef26217621588beb1b007f6e6f8c3b2d4df6752c0855dfa06fe26edd973c981
generated_at: '2026-11-16T12:44:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0ef26217621588beb1b0
source_anchor: Migrates email using the Gmail API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:10+00:00'
  source_content_hash: 0ef26217621588beb1b007f6e6f8c3b2d4df6752c0855dfa06fe26edd973c981
  reading_scope: full_text
---

# Google Apps Migration for Microsoft Outlook（GAMMO）更新版

博客介绍 GAMMO 更新版：支持 Outlook 2013/2016 的 Click-To-Run 版和 Windows 10，改用 Gmail API 迁移邮件，新增 Service Account 命令行认证选项，移除已弃用的 2-legged OAuth 参数。修复项包括改进指数退避重试、空文件夹迁移为标签、Deleted Items 正确迁至 Trash，以及支持优雅取消迁移。

**阅读价值：**管理员可据此判断是否升级 GAMMO 以支持新版 Outlook 和 Windows 10，并了解命令行迁移的新认证方式。

**证据与限制：**面向管理员；更新于当时以完全发布方式推出（1-3天），属历史版本信息，不代表当前可用状态。

[原文](https://workspaceupdates.googleblog.com/2015/10/updated-version-of-google-apps.html)
