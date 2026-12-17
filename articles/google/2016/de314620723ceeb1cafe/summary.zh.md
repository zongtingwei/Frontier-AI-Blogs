---
article_id: de314620723ceeb1cafe
source_content_hash: 0e28972ee6f8da9b9640366afafd49b61d7620aaecbc167ba9aa585b5418f8b1
generated_at: '2026-12-17T05:36:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 0e28972ee6f8da9b9640
source_anchor: when uploading files, you’ll see them appear within the destination
  folder to which you uploaded the file
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:38+00:00'
  source_content_hash: 0e28972ee6f8da9b9640366afafd49b61d7620aaecbc167ba9aa585b5418f8b1
  reading_scope: full_text
---

# Android 版 Google Drive 支持目标文件夹内上传

博客介绍，即将登陆 Google Play 的 Android 版 Google Drive 新增 Inline Uploads。此前上传文件会进入名为 Uploads 的文件夹，而非目标文件夹；更新后文件会直接显示在所上传的目标文件夹中，并提供清晰的上传进度指示。当时采用渐进发布，功能可见可能超过3天。

**阅读价值：**可据此区分新旧上传路径和进度反馈，为当时的 Android 用户说明文件应出现的位置。

**证据与限制：**只描述 Inline Uploads，未给出支持文件类型、失败处理或后台上传行为；新版本当时为逐步推出，并非即时全员可见。

[原文](https://workspaceupdates.googleblog.com/2016/04/upload-directly-to-folder-with-inline.html)
