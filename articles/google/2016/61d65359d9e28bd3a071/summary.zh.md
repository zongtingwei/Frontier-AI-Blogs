---
article_id: 61d65359d9e28bd3a071
source_content_hash: 36fbe62fa5158162adcc9fca6e2d457995fa84513dd006f48f37129dbba2a310
generated_at: '2026-11-16T12:53:18+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 36fbe62fa5158162adcc
source_anchor: compress and download Drive items into multiple 2GB zip files
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:16+00:00'
  source_content_hash: 36fbe62fa5158162adcc9fca6e2d457995fa84513dd006f48f37129dbba2a310
  reading_scope: full_text
---

# Google Drive 网页版文件与文件夹下载改进

博客介绍 Google Drive 下载与归档服务的改进：超过 2GB 的文件夹现在可压缩为多个 2GB zip 文件下载，且文件采用改进的命名结构；同时改进了 Google 表单的处理，并将空文件夹也纳入 zip 压缩包。功能在数周内向 Google Apps 客户推出。

**阅读价值：**用户在备份、共享或迁移大量文件（如含 500 个 PDF 的文件夹）时，可了解单次下载不再受 2GB 限制，并能按命名规则识别多个压缩包。

**证据与限制：**主要为全量上线（1-3 天内可见），Scheduled release 于 2016 年 9 月 6 日推出，影响所有终端用户；公告发布于 2016 年，当前行为以官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2016/08/improvements-to-downloading-files-and-folders-in-Drive.html)
