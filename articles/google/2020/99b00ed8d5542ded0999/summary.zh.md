---
article_id: 99b00ed8d5542ded0999
source_content_hash: 6d3c97bcc7cd9e7d4e722eaf2cd3a4ce80b6d4743859b446a61e44e5eafa1f69
generated_at: '2026-11-16T12:41:21+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6d3c97bcc7cd9e7d4e72
source_anchor: expanding Access checker to Google Slides, to make sure that anyone
  who is viewing
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:21+00:00'
  source_content_hash: 6d3c97bcc7cd9e7d4e722eaf2cd3a4ce80b6d4743859b446a61e44e5eafa1f69
  reading_scope: full_text
---

# Google Slides 接入检查器确保插入的音视频可播放

博客介绍 Google 将 Gmail 与 Google Chat 中的 Access checker 功能扩展到 Google Slides。当用户向演示文稿插入存储在 Drive 中的视频或音频文件时，该功能会自动检查有权访问演示文稿的用户是否也能访问该音视频文件，若无权限则建议修改文件权限，使查看者、评论者、编辑者和所有者都能看到内容。官方还计划未来在演示文稿分享给新用户后对所有 Drive 音视频文件执行检查。

**阅读价值：**帮助演示文稿作者和演讲者在分发或演示前自动发现并修复嵌入音视频的权限问题，避免现场播放失败的尴尬；管理员可参考帮助中心了解如何为组织管理该功能。

**证据与限制：**博客介绍的功能基于 2020 年 8 月的发布信息：Rapid Release 域名自 2020 年 8 月 4 日、Scheduled Release 域名自 2020 年 8 月 26 日起逐步推出，功能默认开启；对多文件的批量检查当时仍在开发中，未给出具体上线时间。

[原文](https://workspaceupdates.googleblog.com/2020/08/access-check-google-slides-audio-video.html)
